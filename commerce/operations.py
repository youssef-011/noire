"""Administrator mutations under SQLite's immediate write transaction."""
from uuid import uuid4

from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.db.models import F, Q
from django.utils.crypto import salted_hmac

from commerce.catalogue.models import Variant
from commerce.orders.models import Order, OrderTransition, Status, StockAdjustment
from commerce.orders.services import CommerceError


# Checkout is the only path from pending to confirmed.
NEXT_STATUS = {
    Status.PENDING: (Status.CANCELLED,),
    Status.CONFIRMED: (Status.PROCESSING, Status.CANCELLED),
    Status.PROCESSING: (Status.SHIPPED, Status.CANCELLED),
    Status.SHIPPED: (Status.DELIVERED,),
    Status.DELIVERED: (),
    Status.CANCELLED: (),
}


class StaleWrite(CommerceError):
    pass


def administrator(user: User) -> bool:
    return User.objects.filter(pk=user.pk, is_active=True).filter(
        Q(is_superuser=True) | Q(is_staff=True, groups__name="Studio administrators")
    ).exists()


def require_administrator(actor: User) -> None:
    # Recheck inside the write lock in case access changed since the request arrived.
    if not administrator(actor):
        raise PermissionDenied


def inventory_revision(variant: Variant) -> str:
    latest = StockAdjustment.objects.filter(variant=variant).order_by("-pk").values_list("pk", flat=True).first()
    return salted_hmac("inventory", f"{variant.pk}:{variant.sku}:{variant.stock}:{latest}").hexdigest()


@transaction.atomic
def adjust_stock(variant_id: int, delta: int, note: str, revision: str, actor: User) -> None:
    require_administrator(actor)
    variant = Variant.objects.get(pk=variant_id)
    if inventory_revision(variant) != revision:
        raise StaleWrite("This balance changed. Reload inventory before adjusting it.")
    if type(delta) is not int or delta == 0 or not 0 <= variant.stock + delta <= 2_147_483_647:
        raise CommerceError("Enter a nonzero whole adjustment that keeps stock within range.")
    if not 1 <= len(note.strip()) <= 180:
        raise CommerceError("Provide an adjustment reason of up to 180 characters.")
    Variant.objects.filter(pk=variant.pk).update(stock=F("stock") + delta)
    StockAdjustment.objects.create(
        variant=variant, reason="correction", note=note.strip(), delta=delta,
        event_key=f"correction/{uuid4()}", actor=actor,
    )


@transaction.atomic
def transition_order(order_id: int, expected: str, target: str, actor: User) -> None:
    require_administrator(actor)
    if target not in NEXT_STATUS.get(expected, ()):
        raise CommerceError("That order transition is unavailable.")
    changed = Order.objects.filter(pk=order_id, status=expected).update(status=target)
    if changed != 1:
        raise StaleWrite("The order status changed. Reload the order to review its history.")

    if target == Status.CANCELLED:
        # Return actual debits, including retired variants. Pending lines may have no sale.
        sales = StockAdjustment.objects.filter(line__order_id=order_id, reason="sale").order_by("line_id")
        for sale in sales:
            StockAdjustment.objects.create(
                variant_id=sale.variant_id, line_id=sale.line_id, reason="return",
                delta=-sale.delta, actor=actor, event_key=f"return/{sale.line_id}",
            )
            Variant.objects.filter(pk=sale.variant_id).update(stock=F("stock") - sale.delta)
    OrderTransition.objects.create(order_id=order_id, previous=expected, current=target, actor=actor)

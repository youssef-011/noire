"""Guest commerce writes run under the configured SQLite IMMEDIATE transactions."""
import json
from dataclasses import asdict, dataclass
from hashlib import sha256
from typing import Literal
from uuid import UUID

from django.db import transaction
from django.db.models import F
from django.utils import timezone

from commerce.branding.models import StoreConfig
from commerce.catalogue.models import Variant
from .domain import MAX_QUANTITY, QuoteLine, total_cents
from .models import (
    Cart, CartLine, CheckoutAttempt, DemoDelivery, Order, OrderLine,
    OrderTransition, Status, StockAdjustment,
)

CONTACTS = ("guest@example.invalid", "visitor@example.invalid")
DESTINATIONS = ("Demo residence", "Demo office")
OUTCOMES = ("approved", "declined")


class CommerceError(ValueError):
    pass


@dataclass(frozen=True)
class Item:
    variant_id: int
    sku: str
    name: str
    size: int
    quantity: int
    price: int
    available: bool

    @property
    def amount(self) -> int:
        return self.quantity * self.price


@dataclass(frozen=True)
class Quote:
    items: tuple[Item, ...]
    currency: str
    shipping_cents: int

    @property
    def total_cents(self) -> int:
        return total_cents(tuple(QuoteLine(i.price, i.quantity) for i in self.items), self.shipping_cents)

    @property
    def subtotal_cents(self) -> int:
        return self.total_cents - self.shipping_cents

    @property
    def ready(self) -> bool:
        return bool(self.items) and all(i.available for i in self.items)

    @property
    def digest(self) -> str:
        return sha256(json.dumps(asdict(self), sort_keys=True).encode()).hexdigest()


def quote(cart: Cart | None) -> Quote:
    # Scalar subqueries share the price read's SQLite snapshot without taking a write lock.
    store = StoreConfig.objects.filter(pk=1)
    rows = CartLine.objects.filter(cart=cart).select_related("variant__product").annotate(
        currency=store.values("currency"), fee=store.values("shipping_cents"),
    ).order_by("variant_id")
    if cart is None or not rows:
        return Quote((), store.get().currency, 0)
    items = []
    for row in rows:
        v = row.variant
        items.append(Item(v.pk, v.sku, v.product.name, v.size_ml, row.quantity, v.price_cents,
                          v.active and v.product.active and v.stock >= row.quantity))
    return Quote(tuple(items), rows[0].currency, rows[0].fee)


@transaction.atomic
def change_bag(owner: str, variant_id: int, action: Literal["add", "update", "remove"], quantity: int) -> None:
    if not owner or action not in ("add", "update", "remove"):
        raise CommerceError("Invalid bag request.")
    if action != "remove" and (type(quantity) is not int or not 1 <= quantity <= MAX_QUANTITY):
        raise CommerceError("Choose a quantity from 1 to 99.")
    if action == "add":
        cart, _ = Cart.objects.get_or_create(session_key=owner, closed=False)
    else:
        cart = Cart.objects.filter(session_key=owner, closed=False).first()
    line = CartLine.objects.filter(cart=cart, variant_id=variant_id).first()
    if action != "add" and line is None:
        raise CommerceError("This item is no longer in your bag.")
    if action == "remove":
        line.delete()
    else:
        v = Variant.objects.filter(pk=variant_id, active=True, product__active=True).first()
        desired = quantity + (line.quantity if action == "add" and line else 0)
        if v is None or desired > MAX_QUANTITY or desired > v.stock:
            raise CommerceError("That quantity is unavailable. Choose fewer units or another size.")
        CartLine.objects.update_or_create(cart=cart, variant=v, defaults={"quantity": desired})
    Cart.objects.filter(pk=cart.pk).update(updated_at=timezone.now())


@dataclass(frozen=True)
class Submission:
    cart_id: int
    key: UUID
    reviewed: str
    contact: str
    destination: str
    outcome: str

    @property
    def fingerprint(self) -> str:
        inputs = [self.reviewed, self.contact, self.destination, self.outcome]
        return sha256(json.dumps(inputs).encode()).hexdigest()


@transaction.atomic
def submit(owner: str, command: Submission) -> Order | None:
    if command.contact not in CONTACTS or command.destination not in DESTINATIONS or command.outcome not in OUTCOMES:
        raise CommerceError("Select a listed demo contact, destination and payment outcome.")
    cart = Cart.objects.filter(pk=command.cart_id, session_key=owner).first()
    if not owner or cart is None:
        raise CommerceError("This checkout is unavailable in this session.")
    prior = CheckoutAttempt.objects.filter(key=command.key).first()
    if prior:
        if prior.cart_id != cart.pk or prior.quote_digest != command.fingerprint:
            raise CommerceError("This submission has changed. Review your bag again.")
        return prior.order
    if cart.closed:
        raise CommerceError("This bag has already been checked out.")
    current = quote(cart)
    if not current.ready or current.digest != command.reviewed:
        raise CommerceError("Items, prices or availability changed. Please review the updated summary.")
    attempt = CheckoutAttempt.objects.create(
        cart=cart, key=command.key, quote_digest=command.fingerprint, result=command.outcome,
    )
    if command.outcome == "declined":
        return None

    order = Order.objects.create(cart=cart, currency=current.currency, shipping_cents=current.shipping_cents,
                                 subtotal_cents=current.subtotal_cents, total_cents=current.total_cents)
    DemoDelivery.objects.create(order=order, contact=command.contact, destination=command.destination)
    for item in current.items:
        debited = Variant.objects.filter(pk=item.variant_id, stock__gte=item.quantity, active=True,
                                         product__active=True).update(stock=F("stock") - item.quantity)
        if debited != 1:
            raise CommerceError("An item became unavailable. Review your bag.")
        line = OrderLine.objects.create(order=order, variant_id=item.variant_id, product_name=item.name,
                                        sku=item.sku, size_ml=item.size, unit_cents=item.price, quantity=item.quantity)
        StockAdjustment.objects.create(line=line, variant_id=item.variant_id, delta=-item.quantity,
                                      reason="sale", event_key=f"sale/{line.pk}")
    OrderTransition.objects.create(order=order, previous=Status.PENDING, current=Status.CONFIRMED)
    order.status = Status.CONFIRMED
    order.confirmed_at = timezone.now()
    order.save(update_fields=["status", "confirmed_at"])
    cart.closed = True
    cart.save(update_fields=["closed", "updated_at"])
    attempt.order = order
    attempt.save(update_fields=["order"])
    return order

import uuid

from django.conf import settings
from django.db import models
from django.db.models import F, Q

from commerce.catalogue.models import Variant
from .domain import MAX_QUANTITY


class Cart(models.Model):
    objects = models.Manager()
    session_key = models.CharField(max_length=40)
    closed = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["session_key"], condition=Q(closed=False),
                                                name="one_open_cart_per_session")]


class CartLine(models.Model):
    objects = models.Manager()
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    variant = models.ForeignKey(Variant, on_delete=models.PROTECT)
    quantity = models.PositiveSmallIntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["cart", "variant"], name="unique_cart_variant"),
            models.CheckConstraint(condition=Q(quantity__range=(1, MAX_QUANTITY)), name="cart_quantity_bounds"),
        ]


class Status(models.TextChoices):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PROCESSING = "processing"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class Order(models.Model):
    objects = models.Manager()
    reference = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    cart = models.ForeignKey(Cart, on_delete=models.PROTECT)
    status = models.CharField(max_length=12, choices=Status, default=Status.PENDING)
    confirmed_at = models.DateTimeField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    currency = models.CharField(max_length=3)
    shipping_cents = models.PositiveIntegerField()
    subtotal_cents = models.PositiveIntegerField()
    total_cents = models.PositiveIntegerField()

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(total_cents=F("subtotal_cents") + F("shipping_cents")), name="order_total"),
            models.CheckConstraint(condition=Q(status__in=Status.values), name="known_order_status"),
            models.UniqueConstraint(fields=["cart"], condition=Q(confirmed_at__isnull=False), name="one_purchase_per_cart"),
            models.CheckConstraint(condition=Q(status__in=[Status.PENDING, Status.CANCELLED]) | Q(confirmed_at__isnull=False),
                                   name="purchased_order_has_confirmation"),
        ]


class DemoDelivery(models.Model):
    objects = models.Manager()
    order = models.OneToOneField(Order, on_delete=models.PROTECT)
    contact = models.CharField(max_length=40)
    destination = models.CharField(max_length=32)


class OrderLine(models.Model):
    objects = models.Manager()
    order = models.ForeignKey(Order, on_delete=models.PROTECT)
    variant = models.ForeignKey(Variant, on_delete=models.PROTECT)
    product_name = models.CharField(max_length=120)
    sku = models.CharField(max_length=48)
    size_ml = models.PositiveSmallIntegerField()
    unit_cents = models.PositiveIntegerField()
    quantity = models.PositiveSmallIntegerField()

    class Meta:
        constraints = [models.CheckConstraint(condition=Q(quantity__range=(1, MAX_QUANTITY)), name="order_quantity_bounds"),
                       models.UniqueConstraint(fields=["order", "variant"], name="unique_order_variant")]


class CheckoutAttempt(models.Model):
    objects = models.Manager()
    key = models.UUIDField(unique=True)
    cart = models.ForeignKey(Cart, on_delete=models.PROTECT)
    quote_digest = models.CharField(max_length=64)
    order = models.OneToOneField(Order, on_delete=models.PROTECT, null=True)
    result = models.CharField(max_length=12, default="pending")

    class Meta:
        constraints = [models.CheckConstraint(condition=Q(result__in=["pending", "approved", "declined"]), name="simulator_result")]


class OrderTransition(models.Model):
    objects = models.Manager()
    order = models.ForeignKey(Order, on_delete=models.PROTECT)
    previous = models.CharField(max_length=12, choices=Status, blank=True)
    current = models.CharField(max_length=12, choices=Status)
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)


class StockAdjustment(models.Model):
    objects = models.Manager()
    variant = models.ForeignKey(Variant, on_delete=models.PROTECT)
    line = models.ForeignKey(OrderLine, null=True, on_delete=models.PROTECT)
    event_key = models.CharField(max_length=120, unique=True)
    reason = models.CharField(max_length=16)
    note = models.CharField(max_length=180, null=True, blank=True)
    delta = models.IntegerField()
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["line", "reason"], name="one_stock_event_per_line_reason"),
            models.CheckConstraint(condition=~Q(delta=0), name="nonzero_stock_event"),
            models.CheckConstraint(condition=Q(reason="sale", delta__lt=0, line__isnull=False)
                                   | Q(reason="return", delta__gt=0, line__isnull=False)
                                   | Q(reason__in=["opening", "correction"], line__isnull=True), name="stock_event_shape"),
        ]

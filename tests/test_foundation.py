from uuid import uuid4

from django.core.management import call_command
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from commerce.branding.models import StoreConfig
from commerce.catalogue.models import Collection, Product, Variant
from commerce.orders.domain import QuoteLine, total_cents
from commerce.orders.models import Cart, CartLine, CheckoutAttempt, Order, OrderLine, StockAdjustment
from django.utils import timezone


class FoundationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_catalogue", verbosity=0)

    def rejects(self, operation, **kwargs):
        with self.assertRaises(IntegrityError), transaction.atomic():
            operation(**kwargs)

    def test_seed_retains_operational_data(self):
        v = Variant.objects.first()
        Variant.objects.filter(pk=v.pk).update(stock=1, price_cents=21234, sku="EDITED")
        Product.objects.filter(pk=v.product_id).update(name="Edited", active=False)
        StoreConfig.objects.update(shipping_cents=1200)
        call_command("seed_catalogue")
        v.refresh_from_db()
        self.assertEqual((v.stock, v.price_cents, v.sku, v.product.name, v.product.active), (1, 21234, "EDITED", "Edited", False))
        self.assertEqual(StoreConfig.objects.get().shipping_cents, 1200)
        self.assertEqual(tuple(m.objects.count() for m in (Collection, Product, Variant, StockAdjustment)), (3, 12, 24, 24))

    def test_catalogue_constraints(self):
        v = Variant.objects.first()
        self.rejects(Variant.objects.filter(pk=v.pk).update, stock=-1)
        self.rejects(Variant.objects.filter(pk=v.pk).update, price_cents=-1)
        self.rejects(Variant.objects.filter(pk=v.pk).update, size_ml=1)
        self.rejects(Variant.objects.create, product=v.product, size_ml=v.size_ml, sku="other", price_cents=100)
        self.rejects(Variant.objects.exclude(pk=v.pk).update, sku=v.sku)
        self.rejects(Product.objects.exclude(pk=v.product_id).update, slug=v.product.slug)
        self.rejects(StoreConfig.objects.update, id=2)

    def test_cart_order_constraints(self):
        cart = Cart.objects.create(session_key="demo")
        v = Variant.objects.first()
        line = dict(cart=cart, variant=v)
        for qty in (0, 100):
            self.rejects(CartLine.objects.create, **line, quantity=qty)
        CartLine.objects.create(**line, quantity=1)
        self.rejects(CartLine.objects.create, **line, quantity=1)
        amounts = dict(cart=cart, currency="USD", shipping_cents=1000, subtotal_cents=100)
        self.rejects(Order.objects.create, **amounts, total_cents=100)
        order = Order.objects.create(**amounts, total_cents=1100, status="confirmed", confirmed_at=timezone.now())
        self.rejects(Order.objects.create, **amounts, total_cents=1100, status="confirmed", confirmed_at=timezone.now())
        key = uuid4()
        CheckoutAttempt.objects.create(key=key, cart=cart, order=order, result="approved", quote_digest="a"*64)
        self.rejects(CheckoutAttempt.objects.create, key=key, cart=cart, quote_digest="a"*64)
        ol = OrderLine.objects.create(order=order, variant=v, sku=v.sku, size_ml=v.size_ml,
                                      product_name=v.product.name, unit_cents=100, quantity=1)
        event = dict(variant=v, line=ol, reason="sale", delta=-1)
        StockAdjustment.objects.create(**event, event_key="sale/1")
        self.rejects(StockAdjustment.objects.create, **event, event_key="sale/2")
        self.rejects(StockAdjustment.objects.update, delta=1)
        self.rejects(StockAdjustment.objects.filter(event_key="sale/1").delete)
        self.rejects(OrderLine.objects.filter(pk=ol.pk).update, unit_cents=101)

    def test_quote_and_foundation(self):
        self.assertEqual(total_cents((), 1000), 0)
        self.assertEqual(total_cents((QuoteLine(12500, 2),), 1000), 26000)
        with self.assertRaises(ValueError):
            QuoteLine(100, 0)
        self.assertContains(self.client.get(reverse("foundation")), "Fictional fragrance")
        self.assertRedirects(self.client.get("/studio/"), "/studio/login/")

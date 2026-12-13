import os
import subprocess
import sys
from unittest.mock import patch

from django.core.management import call_command
from django.db import IntegrityError, OperationalError, transaction
from django.test import Client, SimpleTestCase, TestCase
from django.urls import reverse

from commerce.branding.models import StoreConfig
from commerce.catalogue.models import Variant
from commerce.orders.models import Cart, CartLine, CheckoutAttempt, Order, OrderLine, OrderTransition, StockAdjustment
from commerce.orders.services import CONTACTS, DESTINATIONS, CommerceError


class GuestCheckoutTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_catalogue")

    def setUp(self):
        self.v = Variant.objects.order_by("pk").first()
        self.url = reverse("bag-edit", args=[self.v.pk, "add"])

    def review(self):
        return {"review": self.client.get("/checkout/").context["token"], "contact": CONTACTS[0],
                "destination": DESTINATIONS[0], "outcome": "approved"}

    def test_bag_edit_and_isolation(self):
        self.assertContains(self.client.get("/bag/"), "Your bag is empty")
        for qty in ("-1", "0", "100", "2.5", "", "9999"):
            self.assertEqual(self.client.post(self.url, {"quantity": qty}).status_code, 400)
        self.assertFalse(CartLine.objects.exists())
        self.assertEqual(self.client.post("/bag/9223372036854775808/add/", {"quantity": 1}).status_code, 404)
        for _ in range(2):
            self.assertRedirects(self.client.post(self.url, {"quantity": 1}), "/bag/")
        self.assertContains(self.client.get("/"), "Bag · 2")
        update = reverse("bag-edit", args=[self.v.pk, "update"])
        self.assertEqual(Client().post(update, {"quantity": 3}).status_code, 400)
        self.assertEqual(self.client.post(update, {"quantity": 99}).status_code, 400)
        self.assertRedirects(self.client.post(update, {"quantity": 3}), "/bag/")
        self.assertContains(self.client.get("/bag/"), "USD 385.00")
        self.assertRedirects(self.client.post(reverse("bag-edit", args=[self.v.pk, "remove"])), "/bag/")
        self.assertFalse(CartLine.objects.exists())
        self.assertEqual(self.v.stock, Variant.objects.get(pk=self.v.pk).stock)

    def test_quantity_and_stock_changes_invalidate_review(self):
        self.client.post(self.url, {"quantity": 1})
        reviewed = self.review()
        self.client.post(self.url, {"quantity": 1})
        self.assertEqual(self.client.post("/checkout/", reviewed).status_code, 409)
        reviewed = self.review()
        Variant.objects.filter(pk=self.v.pk).update(stock=1)
        self.assertEqual(self.client.post("/checkout/", reviewed).status_code, 409)
        self.assertFalse(Order.objects.exists())
        self.assertFalse(CheckoutAttempt.objects.exists())
        self.assertEqual(Variant.objects.get(pk=self.v.pk).stock, 1)

    def test_expired_review_requires_fresh_confirmation(self):
        self.client.post(self.url, {"quantity": 1})
        with patch("django.core.signing.time.time", return_value=1):
            stale = self.review()
        response = self.client.post("/checkout/", stale)
        self.assertContains(response, "expired or is invalid", status_code=400)
        self.assertNotEqual(response.context["token"], stale["review"])
        self.assertFalse(Order.objects.exists())

    def test_distinct_sizes_and_next_bag(self):
        large = Variant.objects.get(product=self.v.product, size_ml=100)
        self.client.post(self.url, {"quantity": 2})
        self.client.post(reverse("bag-edit", args=[large.pk, "add"]), {"quantity": 1})
        self.assertContains(self.client.get("/bag/"), "USD 445.00")
        data = self.review()
        success = self.client.post("/checkout/", data)
        self.assertEqual(success.status_code, 302)
        self.assertEqual(OrderLine.objects.count(), 2)
        self.assertEqual(Variant.objects.get(pk=large.pk).stock, large.stock - 1)
        self.assertEqual(Variant.objects.get(pk=self.v.pk).stock, self.v.stock - 2)
        self.client.post(self.url, {"quantity": 1})
        self.assertRedirects(self.client.post("/checkout/", data), success.url)
        self.assertEqual(Cart.objects.filter(closed=False).count(), 1)
        self.assertContains(self.client.get("/bag/"), "Bag · 1")
        self.assertIn("no-store", self.client.get(success.url)["Cache-Control"])

    def test_confirmation_is_private_even_with_another_valid_bag(self):
        self.client.post(self.url, {"quantity": 1})
        data = self.review()
        other = Client()
        other.post(self.url, {"quantity": 1})
        self.assertEqual(other.post("/checkout/", data).status_code, 409)
        success = self.client.post("/checkout/", data)
        self.assertEqual(other.get(success.url).status_code, 404)
        self.assertEqual(other.post("/checkout/", data).status_code, 409)
        self.assertEqual(self.client.post(success.url).status_code, 405)

    def test_snapshot_replay_and_authorization(self):
        self.client.post(self.url, {"quantity": 2, "price": 1})
        data = self.review()
        data.update(total_cents=0, shipping_cents=0)
        second = self.review()
        self.assertEqual(Client().post("/checkout/", data).status_code, 409)
        success = self.client.post("/checkout/", data)
        self.assertEqual(success.status_code, 302)
        order = Order.objects.get()
        self.assertEqual(order.status, "confirmed")
        self.assertEqual(order.total_cents, self.v.price_cents * 2 + 1000)
        self.assertEqual(order.demodelivery.destination, DESTINATIONS[0])
        with self.assertRaises(IntegrityError), transaction.atomic():
            Order.objects.filter(pk=order.pk).update(currency="EUR")
        self.assertEqual(Variant.objects.get(pk=self.v.pk).stock, self.v.stock - 2)
        self.assertRedirects(self.client.post("/checkout/", data), success.url)
        self.assertEqual(self.client.post("/checkout/", second).status_code, 409)
        self.assertEqual(self.client.post("/checkout/", dict(data, destination=DESTINATIONS[1])).status_code, 409)
        self.assertEqual(Client().get(success.url).status_code, 404)
        self.assertEqual(Order.objects.count(), 1)
        self.assertEqual(StockAdjustment.objects.filter(reason="sale").count(), 1)
        self.assertEqual(OrderTransition.objects.count(), 1)
        self.assertContains(self.client.get("/bag/"), "Your bag is empty")
        Variant.objects.filter(pk=self.v.pk).update(price_cents=1)
        self.assertContains(self.client.get(success.url), "USD 260.00")
        self.assertContains(self.client.get(success.url), "USD 125.00 each")

    def test_decline_stale_quote_and_presets(self):
        self.client.post(self.url, {"quantity": 1})
        data = self.review()
        for field in ("contact", "destination", "outcome"):
            self.assertEqual(self.client.post("/checkout/", {**data, field: "unlisted"}).status_code, 409)
        self.assertEqual(self.client.post("/checkout/", dict(data, review="invalid")).status_code, 400)
        StoreConfig.objects.update(currency="EUR", shipping_cents=999)
        self.assertEqual(self.client.post("/checkout/", data).status_code, 409)
        data = self.review()
        Variant.objects.filter(pk=self.v.pk).update(price_cents=100)
        self.assertEqual(self.client.post("/checkout/", data).status_code, 409)
        decline = dict(self.review(), outcome="declined")
        for _ in range(2):
            self.assertContains(self.client.post("/checkout/", decline), "Simulated payment declined")
        self.assertEqual(CheckoutAttempt.objects.count(), 1)
        self.assertFalse(Order.objects.exists())
        self.assertFalse(Cart.objects.get().closed)
        self.assertEqual(Variant.objects.get(pk=self.v.pk).stock, self.v.stock)
        self.assertEqual(self.client.post("/checkout/", self.review()).status_code, 302)
        self.assertEqual(Order.objects.get().total_cents, 1099)
        self.assertEqual(Order.objects.get().currency, "EUR")

    def test_atomic_multiline_rollback(self):
        other = Variant.objects.exclude(pk=self.v.pk).first()
        self.client.post(self.url, {"quantity": 1})
        self.client.post(reverse("bag-edit", args=[other.pk, "add"]), {"quantity": 1})
        data = self.review()
        create = OrderLine.objects.create
        def interrupted(**kwargs):
            if kwargs["variant_id"] == other.pk:
                raise CommerceError("Simulated interruption")
            return create(**kwargs)
        with patch.object(OrderLine.objects, "create", side_effect=interrupted):
            self.assertEqual(self.client.post("/checkout/", data).status_code, 409)
        self.assertFalse(Order.objects.exists())
        self.assertFalse(CheckoutAttempt.objects.exists())
        self.assertFalse(StockAdjustment.objects.filter(reason="sale").exists())
        self.assertFalse(OrderLine.objects.exists())
        self.assertEqual(Variant.objects.get(pk=self.v.pk).stock, self.v.stock)
        self.assertEqual(Variant.objects.get(pk=other.pk).stock, other.stock)
        self.assertEqual(self.client.post("/checkout/", data).status_code, 302)

    def test_csrf_unavailable_and_busy_retry(self):
        guarded = Client(enforce_csrf_checks=True)
        self.assertEqual(guarded.post(self.url, {"quantity": 1}).status_code, 403)
        self.assertEqual(guarded.post("/checkout/", {}).status_code, 403)
        self.assertEqual(self.client.get(self.url).status_code, 405)
        self.client.post(self.url, {"quantity": 1})
        data = self.review()
        with patch("storefront.commerce.submit", side_effect=OperationalError("database is locked")):
            r = self.client.post("/checkout/", data)
        self.assertEqual(r.status_code, 503)
        self.assertEqual(r.context["token"], data["review"])
        self.v.product.active = False
        self.v.product.save()
        self.assertEqual(self.client.post("/checkout/", data).status_code, 409)
        self.assertFalse(Order.objects.exists())
        self.assertContains(self.client.get("/bag/"), "Requested quantity unavailable")


class SQLiteConcurrencyTests(SimpleTestCase):
    def test_file_backed_races(self):
        subprocess.run([sys.executable, "-m", "tests.checkout_races"], check=True, timeout=60,
                       env={**os.environ, "DJANGO_SETTINGS_MODULE": "config.settings"})

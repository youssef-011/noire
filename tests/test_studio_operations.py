from unittest.mock import patch
from uuid import uuid4

from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied
from django.core.management import call_command
from django.db import IntegrityError, transaction
from django.test import Client, TestCase
from django.urls import reverse

from commerce.catalogue.models import Collection, Product, Variant
from commerce.operations import StaleWrite, adjust_stock, inventory_revision, transition_order
from commerce.orders.models import Cart, Order, OrderLine, OrderTransition, Status, StockAdjustment
from commerce.orders.services import CONTACTS, DESTINATIONS, CommerceError, Submission, change_bag, quote, submit


class OperationsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_catalogue")
        cls.admin = User.objects.create_user("operator", is_superuser=True, is_staff=True)
        cls.staff = User.objects.create_user("staff", is_staff=True)
        cls.product = Product.objects.get(slug="nocturne")
        cls.variant = cls.product.variant_set.get(size_ml=50)
        cls.stock_url = reverse("stock-adjust", args=[cls.variant.pk])
        cls.product_url = reverse("product-edit", args=[cls.product.pk])
        cls.variant_url = reverse("variant-edit", args=[cls.product.pk, cls.variant.pk])

    def setUp(self):
        self.client.force_login(self.admin)

    def purchase(self):
        for variant in self.product.variant_set.all():
            change_bag("guest", variant.pk, "add", 2)
        cart = Cart.objects.get(session_key="guest", closed=False)
        return submit("guest", Submission(cart.pk, uuid4(), quote(cart).digest, CONTACTS[0], DESTINATIONS[0], "approved"))

    def revision(self, url):
        return self.client.get(url).context["form"]["revision"].value()

    def test_permissions_and_csrf_for_every_operation(self):
        order = self.purchase()
        writes = [
            self.product_url, self.variant_url, self.stock_url, reverse("studio-order", args=[order.reference]),
            reverse("product-new"), reverse("variant-new", args=[self.product.pk]),
            reverse("collection-new"), reverse("collection-edit", args=[self.product.collection_id]),
        ]
        anon, staff, guarded = Client(), Client(), Client(enforce_csrf_checks=True)
        staff.force_login(self.staff)
        guarded.force_login(self.admin)
        for url in writes + [reverse("studio-" + name) for name in ("products", "collections", "inventory", "orders")]:
            with self.subTest(url=url):
                self.assertRedirects(anon.get(url), "/studio/login/")
                self.assertEqual(staff.get(url).status_code, 403)
                response = guarded.get(url)
                self.assertEqual(response.status_code, 200)
                self.assertIn("no-store", response["Cache-Control"])
                if url in writes:
                    self.assertRedirects(anon.post(url), "/studio/login/")
                    self.assertEqual(staff.post(url).status_code, 403)
                    self.assertEqual(guarded.post(url).status_code, 403)
        with self.assertRaises(PermissionDenied):
            transition_order(order.pk, "confirmed", "processing", self.staff)
        with self.assertRaises(PermissionDenied):
            adjust_stock(self.variant.pk, 1, "Count", inventory_revision(self.variant), self.staff)

    def test_collection_product_and_size_creation(self):
        create = reverse("collection-new")
        chapter = dict(code="demo", name="Demo", slug="demo", intro="Demo collection", position=1)
        self.assertRedirects(self.client.post(create, chapter), reverse("studio-collections"))
        self.assertEqual(self.client.post(create, chapter).status_code, 400)
        group = Collection.objects.get(code="demo")
        edit = reverse("collection-edit", args=[group.pk])
        chapter.update(revision=self.revision(edit), name="Revised")
        self.assertRedirects(self.client.post(edit, chapter), reverse("studio-collections"))
        self.assertEqual(self.client.post(edit, chapter).status_code, 409)
        data = dict(code="DEMO", slug="demo", collection=group.pk, name="Sample", position=0,
                    family="Woody", signature="Amber, Amber, Oak", description="Study")
        self.assertEqual(self.client.post(reverse("product-new"), data).status_code, 400)
        data["signature"] = "Amber, Mint, Oak"
        self.assertEqual(self.client.post(reverse("product-new"), data).status_code, 302)
        p = Product.objects.get(code="DEMO")
        self.assertFalse(p.active)
        size = reverse("variant-new", args=[p.pk])
        variant = dict(sku="DEMO-50", size_ml=50, price="111.99", active="on", stock=900,
                       revision=self.revision(size))
        self.assertEqual(self.client.post(size, variant).status_code, 302)
        created = p.variant_set.get()
        self.assertEqual((created.stock, created.price_cents), (0, 11199))
        self.assertEqual(self.client.post(size, dict(variant, sku="other")).status_code, 400)
        self.assertEqual(self.client.post(size, dict(variant, size_ml=30)).status_code, 400)
        url = reverse("product-edit", args=[p.pk])
        data.update(active="on", revision=self.revision(url), position=2, slug="changed")
        self.assertRedirects(self.client.post(url, data), url)
        self.assertContains(self.client.get("/shop/", {"collection": "demo"}), "Sample")
        self.assertContains(self.client.get("/fragrances/demo/"), "111.99")
        self.assertContains(self.client.get("/"), "Revised")

    def test_pricing_stale_write_retirement_and_snapshot(self):
        order = self.purchase()
        data = dict(sku=self.variant.sku, price="123.45", active="on", stock=100, size_ml=100,
                    revision=self.revision(self.variant_url))
        for value in ["-10", "0", "NaN", "12.349", "99999999999"]:
            self.assertEqual(self.client.post(self.variant_url, dict(data, price=value)).status_code, 400)
        self.assertRedirects(self.client.post(self.variant_url, data), self.product_url)
        self.assertContains(self.client.get("/fragrances/nocturne/"), "USD 123.45")
        self.assertContains(self.client.post(self.variant_url, dict(data, price="112")), 'value="112"', status_code=409)
        self.variant.refresh_from_db()
        self.assertEqual((self.variant.price_cents, self.variant.size_ml, self.variant.stock), (12345, 50, 6))
        self.assertEqual(order.orderline_set.get(variant=self.variant).unit_cents, 12500)
        data.pop("active")
        data["revision"] = self.revision(self.variant_url)
        self.client.post(self.variant_url, data)
        self.assertContains(self.client.get("/fragrances/nocturne/?size=50"), "This size is unavailable")
        self.assertEqual(self.client.get(reverse("variant-edit", args=[self.product.pk + 1, self.variant.pk])).status_code, 404)

    def test_adjustment_audit_validation_and_replay(self):
        data = dict(revision=self.revision(self.stock_url), delta=-2, note="Counted demo stock")
        for change in [dict(delta=0), dict(delta=-9), dict(delta="1.2"), dict(note="  "), dict(delta=2147483647)]:
            self.assertEqual(self.client.post(self.stock_url, {**data, **change}).status_code, 400)
        self.assertRedirects(self.client.post(self.stock_url, data), self.stock_url)
        self.assertEqual(self.client.post(self.stock_url, data).status_code, 409)
        self.variant.refresh_from_db()
        self.assertEqual(self.variant.stock, 6)
        event = StockAdjustment.objects.get(reason="correction")
        self.assertEqual((event.actor, event.delta, event.note), (self.admin, -2, data["note"]))
        with self.assertRaises(IntegrityError), transaction.atomic():
            StockAdjustment.objects.filter(pk=event.pk).update(note="rewrite")
        with patch.object(StockAdjustment.objects, "create", side_effect=RuntimeError), self.assertRaises(RuntimeError):
            adjust_stock(self.variant.pk, 1, "Recount", inventory_revision(self.variant), self.admin)
        self.variant.refresh_from_db()
        self.assertEqual(self.variant.stock, 6)

    def test_progression_confirmation_and_terminal_guards(self):
        order = self.purchase()
        url = reverse("studio-order", args=[order.reference])
        status = dict(expected="confirmed", target="processing")
        self.assertEqual(self.client.post(url, status).status_code, 400)
        status["confirm"] = "on"
        self.assertEqual(self.client.post(url, dict(status, target="shipped")).status_code, 400)
        self.assertRedirects(self.client.post(url, status), url)
        self.assertEqual(self.client.post(url, status).status_code, 409)
        self.assertContains(self.client.get("/studio/orders/?status=processing"), str(order.reference))
        self.assertNotContains(self.client.get("/studio/orders/?status=confirmed"), str(order.reference))
        for before, after in [("processing", "shipped"), ("shipped", "delivered")]:
            transition_order(order.pk, before, after, self.admin)
            with self.assertRaises(CommerceError):
                transition_order(order.pk, after, "cancelled", self.admin)
        self.assertEqual(order.ordertransition_set.filter(actor=self.admin).count(), 3)
        self.assertEqual(StockAdjustment.objects.filter(reason="return").count(), 0)

    def test_processing_cancellation_and_atomic_rollback(self):
        order = self.purchase()
        transition_order(order.pk, "confirmed", "processing", self.admin)
        Variant.objects.filter(pk=self.variant.pk).update(active=False)
        with patch.object(OrderTransition.objects, "create", side_effect=RuntimeError), self.assertRaises(RuntimeError):
            transition_order(order.pk, "processing", "cancelled", self.admin)
        order.refresh_from_db()
        self.assertEqual(order.status, Status.PROCESSING)
        self.assertEqual(list(self.product.variant_set.order_by("size_ml").values_list("stock", flat=True)), [6, 2])
        self.assertFalse(StockAdjustment.objects.filter(reason="return").exists())
        url = reverse("studio-order", args=[order.reference])
        data = dict(expected="processing", target="cancelled", confirm="on")
        self.assertRedirects(self.client.post(url, data), url)
        self.assertEqual(self.client.post(url, data).status_code, 409)
        self.assertEqual(list(self.product.variant_set.order_by("size_ml").values_list("stock", flat=True)), [8, 4])
        self.assertEqual(StockAdjustment.objects.filter(reason="return", actor=self.admin).count(), 2)
        with self.assertRaises(StaleWrite):
            transition_order(order.pk, "processing", "cancelled", self.admin)
        with self.assertRaises(CommerceError):
            transition_order(order.pk, "cancelled", "processing", self.admin)

    def test_pending_cancellation_does_not_credit_unsold_items(self):
        order = Order.objects.create(cart=Cart.objects.create(session_key="test"), currency="USD",
                                     subtotal_cents=100, shipping_cents=0, total_cents=100)
        OrderLine.objects.create(order=order, variant=self.variant, quantity=1, unit_cents=100,
                                 product_name="Sample", size_ml=50, sku="sample")
        transition_order(order.pk, "pending", "cancelled", self.admin)
        self.variant.refresh_from_db()
        self.assertEqual(self.variant.stock, 8)
        self.assertFalse(StockAdjustment.objects.filter(reason="return").exists())

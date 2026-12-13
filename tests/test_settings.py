from struct import pack
from unittest.mock import patch
import zlib

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.db import OperationalError
from django.test import Client, TestCase
from django.urls import reverse

from commerce.branding.images import SIGNATURE, chunk
from commerce.branding.models import BrandImage, StoreConfig
from commerce.catalogue.models import Variant
from commerce.orders.models import Order
from commerce.orders.services import CONTACTS, DESTINATIONS

ROOT = "/studio/settings/"


def png(w=32, h=32, rows=None):
    header = pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    if rows is None:
        rows = (b"\0" + b"rgb" * w) * h
    return (SIGNATURE + chunk(b"IHDR", header) + chunk(b"tEXt", b"secret metadata")
            + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


def upload(data, name="image.png", mime="image/png"):
    return SimpleUploadedFile(name, data, content_type=mime)


class SettingsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_catalogue")
        cls.admin = User.objects.create_user("operator", is_superuser=True)
        cls.ordinary = User.objects.create_user("staff", is_staff=True)

    def setUp(self):
        self.client.force_login(self.admin)

    def draft(self, panel="", **edits):
        form = self.client.get(ROOT + panel).context["form"]
        values = {field.name: field.value() for field in form if field.value() is not None}
        return {**values, **edits}

    def save(self, panel="", **edits):
        response = self.client.post(ROOT + panel, self.draft(panel, **edits))
        self.assertRedirects(response, ROOT + panel)

    def test_access_csrf_and_private_settings(self):
        anon, staff, guarded = Client(), Client(), Client(enforce_csrf_checks=True)
        staff.force_login(self.ordinary)
        guarded.force_login(self.admin)
        for panel in ("", "homepage/", "information/", "shipping/", "currency/", "preview/hero/"):
            with self.subTest(panel=panel):
                url = ROOT + panel
                self.assertRedirects(anon.get(url), "/studio/login/")
                self.assertEqual(staff.get(url).status_code, 403)
                self.assertEqual(staff.post(url).status_code, 403)
                self.assertEqual(guarded.post(url).status_code, 403)
        self.assertIn("no-store", guarded.get(ROOT)["Cache-Control"])
        self.assertEqual(guarded.get(ROOT + "other/").status_code, 404)

    def test_rebrand_without_changing_prices_or_order_data(self):
        prices = list(Variant.objects.order_by("pk").values_list("price_cents", "stock"))
        self.assertContains(self.client.get("/"), "noire-home-hero-16x9.jpg")
        self.assertNotContains(self.client.get("/"), "Store information")
        self.save(brand_name="Aster House", walnut="#502447", display_font="Manrope",
                  interface_font="Cormorant Garamond", currency="EUR", shipping_cents=0)
        self.save("homepage/", eyebrow="Aster", tagline="In bloom.", introduction="A new season.",
                  action="See all", collection_heading="Season one")
        self.save("information/", contact_email="hello@example.com", instagram="https://instagram.com/aster",
                  privacy_policy="<script>demo</script>", returns_policy="Illustrative returns.")
        call_command("seed_catalogue")
        for url in ("/", "/shop/", "/fragrances/nocturne/", "/bag/", "/information/"):
            page = self.client.get(url)
            for item in ("Aster House", "--accent:#502447", '--display:"Manrope"', '--body:"Cormorant Garamond"',
                         "Store information"):
                self.assertContains(page, item)
            for item in ("NOIRÉ", "noire-home-hero", "n-32-dark", "The Signature Collection"):
                self.assertNotContains(page, item)
        for item in ("In bloom.", "A new season.", "See all", "Season one"):
            self.assertContains(self.client.get("/"), item)
        info = self.client.get("/information/")
        for item in ("hello@example.com", "https://instagram.com/aster", "&lt;script&gt;", "USD 10.00"):
            self.assertContains(info, item)
        self.assertNotContains(info, "<script>demo")
        self.assertEqual(list(Variant.objects.order_by("pk").values_list("price_cents", "stock")), prices)

    def test_input_boundaries_and_conflict(self):
        for panel, invalid in [
            ("", {"ivory": "#111111"}), ("", {"walnut": "url(x)"}), ("", {"display_font": "injected"}),
            ("", {"brand_name": " "}), ("information/", {"contact_email": "invalid"}),
            ("information/", {"instagram": "javascript:alert(1)"}),
            ("information/", {"pinterest": "https://pinterest.com.attacker.invalid/test"}),
            ("shipping/", {"shipping": "1.123"}), ("shipping/", {"shipping": "-1"}),
            ("currency/", {"currency": "JPY"}), ("currency/", {"currency": "GBP", "shipping": "1", "confirm": "on"}),
        ]:
            self.assertEqual(self.client.post(ROOT + panel, self.draft(panel, **invalid)).status_code, 400)
        old = self.draft(brand_name="Stale name")
        self.save("shipping/", shipping="0")
        self.assertContains(self.client.post(ROOT, old), "Stale name", status_code=409)
        self.assertEqual(StoreConfig.objects.get().brand_name, "NOIRÉ")
        self.assertEqual(StoreConfig.objects.get().shipping_cents, 0)

    def test_images_versioning_and_removal(self):
        preview = self.client.post(ROOT + "preview/logo/", {"logo": upload(png())})
        self.assertEqual(preview.status_code, 200)
        self.assertFalse(BrandImage.objects.exists())
        self.save(logo=upload(png()), favicon=upload(png()))
        self.save("homepage/", hero=upload(png(160, 90)))
        first = self.client.get("/").context["images"]
        for key, url in first.items():
            self.assertTrue(url.startswith("/brand/" + key + "/"))
            image = self.client.get(url)
            self.assertEqual(image["Content-Type"], "image/png")
            self.assertEqual(image["X-Content-Type-Options"], "nosniff")
            self.assertNotIn(b"metadata", image.content)
            self.assertTrue(image.content.startswith(SIGNATURE))
        self.save(logo=upload(png(64, 32)), remove_favicon="on")
        self.assertNotEqual(self.client.get("/").context["images"]["logo"], first["logo"])
        for key in ("logo", "favicon"):
            self.assertEqual(self.client.get(first[key]).status_code, 404)
        self.assertEqual(BrandImage.objects.count(), 2)
        self.save("homepage/", remove_hero="on")
        self.assertContains(self.client.get("/"), "noire-home-hero-16x9.jpg")

    def test_reject_unsafe_images_atomically(self):
        self.assertEqual(self.client.post(ROOT, {"logo": upload(b"x")}, CONTENT_LENGTH="99999999").status_code, 413)
        for bad in (upload(b"<svg/>"), upload(png(), "logo.svg"), upload(png(), mime="text/html"),
                    upload(png() + b"<html>"), upload(png()[:-2]), upload(png(33, 32)),
                    upload(png(513, 513)), upload(png(rows=b"\0" * 1000000)),
                    upload(png(rows=b"\x05" * (97 * 32))), upload(b"x" * 1048577)):
            data = self.draft(brand_name="Rejected", logo=upload(png()), favicon=bad)
            self.assertEqual(self.client.post(ROOT, data).status_code, 400)
        self.assertEqual(self.client.post(ROOT + "homepage/", self.draft("homepage/", hero=upload(png()))).status_code, 400)
        self.assertFalse(BrandImage.objects.exists())
        self.assertEqual(StoreConfig.objects.get().revision, 1)

    def test_currency_reprice_snapshots_and_checkout_review(self):
        buyer = Client()
        variant = Variant.objects.get(product__slug="nocturne", size_ml=50)
        add = reverse("bag-edit", args=[variant.pk, "add"])
        edit = reverse("variant-edit", args=[variant.product_id, variant.pk])
        previous = self.client.get(edit).context["form"]["revision"].value()

        def checkout():
            buyer.post(add, {"quantity": 1})
            return dict(review=buyer.get("/checkout/").context["token"], contact=CONTACTS[0],
                        destination=DESTINATIONS[0], outcome="approved")

        receipt = buyer.post("/checkout/", checkout()).url
        stale = checkout()
        new_prices = {f"price_{v.pk}": "125.00" for v in Variant.objects.all()}
        self.save("currency/", currency="EUR", shipping="7.50", confirm="on", **new_prices)
        self.assertEqual(Variant.objects.filter(price_cents=12500).count(), 24)
        self.assertContains(buyer.get(receipt), "USD 135.00")
        self.assertEqual(buyer.post("/checkout/", stale).status_code, 409)
        self.assertContains(buyer.get("/bag/"), "EUR 132.50")
        self.assertEqual(self.client.post(edit, {"revision": previous, "price": "130", "sku": variant.sku}).status_code, 409)
        stale["review"] = buyer.get("/checkout/").context["token"]
        self.assertEqual(buyer.post("/checkout/", stale).status_code, 302)
        self.assertEqual(Order.objects.get(currency="EUR").total_cents, 13250)

    def test_currency_conflict_and_rollback(self):
        prices = {f"price_{v.pk}": "93.50" for v in Variant.objects.all()}
        data = self.draft("currency/", currency="GBP", shipping="1", confirm="on", **prices)
        with patch.object(StoreConfig, "save", side_effect=OperationalError("database is locked")):
            self.assertEqual(self.client.post(ROOT + "currency/", data).status_code, 503)
        self.assertFalse(Variant.objects.filter(price_cents=9350).exists())
        Variant.objects.update(price_cents=9200)
        self.assertEqual(self.client.post(ROOT + "currency/", data).status_code, 409)
        self.assertEqual(Variant.objects.filter(price_cents=9200).count(), 24)
        self.assertEqual(StoreConfig.objects.get().currency, "USD")

from secrets import token_urlsafe
from time import time
from unittest.mock import patch

from django.contrib.auth.models import Group, User
from django.core.cache import cache
from django.core.management import call_command
from django.test import Client, TestCase
from django.urls import reverse

from commerce.branding.models import StoreConfig
from commerce.catalogue.models import Product, Variant


class DiscoveryTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_catalogue")

    def test_accent_notes_and_combined_filters(self):
        for query, name in [("cafe", "Café Noir"), ("CAFÉ", "Café Noir"), ("cacao", "Café Noir"),
                            ("santal prive", "Santal Privé"), ("l'aube", "L’Aube")]:
            page = self.client.get("/shop/", {"q": query}).context["page"]
            self.assertIn(name, [p.name for p in page])
        product = Product.objects.get(slug="cafe-noir")
        params = {"collection": product.collection.slug, "family": product.family, "q": "tonka"}
        self.assertEqual(list(self.client.get("/shop/", params).context["page"]), [product])
        params["collection"] = "private-rituals"
        self.assertContains(self.client.get("/shop/", params), "No fragrances match")

    def test_pagination_direct_detail_and_pricing(self):
        products = list(Product.objects.order_by("code"))
        pages = [self.client.get("/shop/", {"page": n}).context["page"] for n in [1, 2]]
        self.assertEqual(list(pages[0]) + list(pages[1]), products)
        for p in products:
            for v in p.variant_set.all():
                r = self.client.get(reverse("detail", args=[p.slug]), {"size": v.size_ml})
                self.assertContains(r, f"USD {v.price_cents // 100}.{v.price_cents % 100:02d}")
                self.assertEqual(r.context["selected"], v)

    def test_operational_visibility_and_availability(self):
        p = Product.objects.first()
        url = reverse("detail", args=[p.slug])
        Variant.objects.filter(product=p, size_ml=50).update(stock=0)
        self.assertContains(self.client.get(url, {"size": 50}), "Currently unavailable")
        Variant.objects.filter(product=p).update(active=False)
        self.assertContains(self.client.get(url), "This size is unavailable")
        p.active = False
        p.save()
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertNotContains(self.client.get("/shop/"), url)
        self.assertEqual(self.client.post("/shop/").status_code, 405)

    def test_shop_offers_only_available_prices_and_bounded_quantities(self):
        sizes = Variant.objects.filter(product__slug="nocturne")
        sizes.filter(size_ml=50).update(stock=0)
        sizes.filter(size_ml=100).update(stock=120)
        self.assertContains(self.client.get("/shop/?q=nocturne"), "From USD 185.00")
        self.assertContains(self.client.get("/fragrances/nocturne/"), 'max="99"')
        sizes.update(stock=0)
        self.assertContains(self.client.get("/shop/?q=nocturne"), "Unavailable")

    def test_theme_validation(self):
        StoreConfig.objects.update(brand_name="Demo House", palette={"walnut": "#523126"}, display_font="Manrope")
        r = self.client.get("/")
        for value in ("Demo House", "--accent:#523126", '--display:"Manrope"'):
            self.assertContains(r, value)
        StoreConfig.objects.update(palette={"ivory": "#10191C", "walnut": "url(invalid)"}, display_font="invalid")
        r = self.client.get("/")
        self.assertContains(r, "--surface:#EDE7DB")
        self.assertNotContains(r, "url(invalid)")


class StudioTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_catalogue")
        cls.password = token_urlsafe(32)
        cls.admin = User.objects.create_user("operator", password=cls.password, is_staff=True)
        cls.admin.groups.add(Group.objects.create(name="Studio administrators"))
        cls.ordinary = User.objects.create_user("visitor", password=cls.password)

    def setUp(self):
        cache.clear()
        self.browser = Client(enforce_csrf_checks=True)

    def test_csrf_session_and_logout(self):
        self.assertRedirects(self.browser.get("/studio/"), "/studio/login/")
        anonymous_session = self.browser.session.session_key
        self.browser.get("/studio/login/")
        data = {"username": self.admin.username, "password": self.password}
        self.assertEqual(self.browser.post("/studio/login/", data).status_code, 403)
        data["csrfmiddlewaretoken"] = self.browser.cookies["csrftoken"].value
        self.assertRedirects(self.browser.post("/studio/login/?next=https://example.invalid", data), "/studio/")
        self.assertNotEqual(self.browser.session.session_key, anonymous_session)
        self.assertTrue(self.browser.cookies["sessionid"]["httponly"])
        self.assertEqual(self.browser.cookies["sessionid"]["samesite"], "Lax")
        overview = self.browser.get("/studio/")
        self.assertContains(overview, "Operations overview")
        self.assertEqual(overview.context["products"], 12)
        self.assertEqual(overview.context["variants"], {"count": 24, "units": 144})
        self.assertIn("no-store", overview["Cache-Control"])
        self.assertEqual(overview["X-Frame-Options"], "DENY")
        self.assertEqual(overview["X-Content-Type-Options"], "nosniff")
        self.assertEqual(overview["Referrer-Policy"], "same-origin")
        self.assertEqual(self.browser.get("/studio/logout/").status_code, 405)
        self.assertEqual(self.browser.post("/studio/logout/").status_code, 403)
        self.assertRedirects(self.browser.post("/studio/logout/", {"csrfmiddlewaretoken": self.browser.cookies["csrftoken"].value}), "/studio/login/")
        self.assertRedirects(self.browser.get("/studio/"), "/studio/login/")

    def test_ordinary_staff_and_revoked_access(self):
        r = self.client.post("/studio/login/", {"username": self.ordinary.username, "password": self.password})
        self.assertContains(r, "Unable to sign in")
        self.assertNotIn("_auth_user_id", self.client.session)
        self.client.force_login(self.ordinary)
        self.assertEqual(self.client.get("/studio/").status_code, 403)
        self.admin.groups.clear()
        self.client.force_login(self.admin)
        self.assertEqual(self.client.get("/studio/").status_code, 403)
        self.admin.is_superuser = True
        self.admin.save()
        self.assertContains(self.client.get("/studio/"), "Operations overview")
        self.admin.is_active = False
        self.admin.save()
        self.assertRedirects(self.client.get("/studio/"), "/studio/login/")

    def test_login_throttle(self):
        for _ in range(5):
            self.client.post("/studio/login/", {"username": "missing", "password": self.password})
        credentials = {"username": self.admin.username, "password": self.password}
        limited = self.client.post("/studio/login/", credentials)
        self.assertEqual(limited.status_code, 429)
        self.assertEqual(limited["Retry-After"], "300")
        self.assertNotIn("_auth_user_id", self.client.session)
        with patch("time.time", return_value=time() + 301):
            self.assertRedirects(self.client.post("/studio/login/", credentials), "/studio/")

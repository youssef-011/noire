import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import skipUnless

from django.conf import settings
from django.core.management import call_command
from django.test import SimpleTestCase, TestCase

from commerce.branding.models import StoreConfig
from storefront.import_photos import import_photos, prepare
from storefront.photography import HOUSE, NAMES, SLOTS, asset, renditions

HERO = settings.BASE_DIR / "docs/design/prototype/images/home/noire-home-hero-16x9.jpg"


class RegistryTests(SimpleTestCase):
    def test_registry_matches_catalogue_and_handoff(self):
        data = json.loads((settings.BASE_DIR / "data/catalogue/signature-collection.json").read_text("utf8"))
        manifest = (settings.BASE_DIR / "docs/design/ASSET_MANIFEST.md").read_text("utf8")
        self.assertEqual(data["brand"]["name"], HOUSE)
        self.assertEqual(len(NAMES), 15)
        for group, slots in SLOTS.items():
            self.assertEqual(set(slots), {item["slug"] for item in data[group]})
            for slug in slots:
                suffix = "4x5" if group == "products" else "16x9"
                self.assertIn(f"`{slug}-{suffix}.jpg`", manifest)
        self.assertIn(("shop-1200.jpg", 1200, 1200), list(renditions("products")))
        self.assertIn(("detail-1600.jpg", 1600, 2000), list(renditions("products")))
        self.assertIn(("chapter-1800.jpg", 1800, 1013), list(renditions("collections")))
        self.assertIn(("chapter-480.jpg", 480, 270), list(renditions("collections")))

    def test_nocturne_square_frames_bottle_and_keeps_portrait(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            inbox, work = root / "input", root / "stage"
            inbox.mkdir()
            work.mkdir()
            # Preparing jobs reads JPEG bytes but does not run the encoder.
            (inbox / "nocturne-4x5.jpg").write_bytes(HERO.read_bytes())
            job, = prepare(inbox, work, root / "output", replace=False)
            self.assertEqual(job["square_top"], 88)
            self.assertIn(("detail-1600.jpg", 1600, 2000), job["outputs"])
            self.assertIn(("shop-1200.jpg", 1200, 1200), job["outputs"])

    def test_invalid_input_never_publishes(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            inbox = root / "input"
            inbox.mkdir()
            output = root / "catalogue"
            for name in ("other-4x5.jpg", "nocturne-4x5.jpg", "nocturne-4x5.png"):
                file = inbox / name
                file.write_bytes(b"invalid")
                with self.assertRaises(ValueError):
                    import_photos(inbox, output)
                self.assertFalse(output.exists())
                file.unlink()
            self.assertIsNone(asset(output, "shop", "../nocturne", "Not a slot"))

    @skipUnless(os.name == "nt", "Uses the built-in Windows JPEG codec")
    def test_reject_wrong_dimensions_and_unmanaged_replacement(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            inbox = root / "input"
            inbox.mkdir()
            output = root / "catalogue"
            source = inbox / "nocturne-4x5.jpg"
            source.write_bytes(HERO.read_bytes())
            with self.assertRaisesRegex(ValueError, "1600 x 2000"):
                import_photos(inbox, output)
            self.assertFalse(output.exists())
            folder = output / "products/nocturne"
            folder.mkdir(parents=True)
            (folder / "other").write_text("preserve")
            with self.assertRaisesRegex(ValueError, "unmanaged"):
                import_photos(inbox, output, replace=True)
            self.assertTrue((folder / "other").exists())


class StorefrontPhotoTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_catalogue")

    def test_empty_corrupt_and_removed_slots(self):
        with TemporaryDirectory() as temp, self.settings(CATALOGUE_IMAGES=Path(temp)):
            self.assertContains(self.client.get("/"), "noire-home-hero-16x9.jpg")
            self.assertContains(self.client.get("/"), 'class="chapter tone-', count=3)
            self.assertContains(self.client.get("/shop/"), 'class="specimen"', count=8)
            self.assertContains(self.client.get("/shop/?page=2"), 'class="specimen"', count=4)
            directory = Path(temp) / "products/nocturne"
            directory.mkdir(parents=True)
            index = directory / "index.json"
            photo = directory / "detail-480.jpg"
            photo.write_bytes(b"damaged")
            for raw in ("invalid", '{"detail-480.jpg":"mismatch"}'):
                index.write_text(raw)
                page = self.client.get("/fragrances/nocturne/")
                self.assertContains(page, 'class="specimen"')
                self.assertNotContains(page, "/static/catalogue/")
            photo.unlink()
            self.assertContains(self.client.get("/fragrances/nocturne/"), "Add to bag")
            StoreConfig.objects.update(brand_name="Aster House")
            self.assertNotContains(self.client.get("/"), "noire-home-hero")

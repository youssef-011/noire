import json

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from commerce.branding.models import StoreConfig
from commerce.catalogue.models import Collection, Product, Variant
from commerce.orders.models import StockAdjustment

# Fictional USD prices from the approved D02 prototype, by stable catalogue ID.
DEMO_PRICES = {
    "NOI-AD-001": (125, 185), "NOI-AD-002": (135, 195), "NOI-AD-003": (145, 215),
    "NOI-AD-004": (115, 175), "NOI-PR-005": (125, 185), "NOI-PR-006": (135, 195),
    "NOI-PR-007": (145, 215), "NOI-PR-008": (115, 175), "NOI-BL-009": (105, 165),
    "NOI-BL-010": (125, 185), "NOI-BL-011": (135, 195), "NOI-BL-012": (145, 215),
}


class Command(BaseCommand):
    help = "Create missing demonstration records and retain existing operational values."

    @transaction.atomic
    def handle(self, *args, **options):
        source = settings.BASE_DIR / "data/catalogue/signature-collection.json"
        data = json.loads(source.read_text(encoding="utf-8"))
        products = data["products"]
        if len(products) != 12 or {p["id"] for p in products} != DEMO_PRICES.keys():
            raise CommandError("Unexpected Signature Collection identifiers")
        collections = {}
        for row in data["collections"]:
            collections[row["id"]], _ = Collection.objects.get_or_create(
                code=row["id"], defaults={k: row[k] for k in ("name", "slug", "intro")})
        if len(collections) != 3:
            raise CommandError("Expected three collection chapters")
        identity = data["identity"]
        StoreConfig.objects.get_or_create(pk=1, defaults={
            "brand_name": data["brand"]["name"], "tagline": data["brand"]["tagline"],
            "display_font": identity["displayFont"], "interface_font": identity["interfaceFont"],
            "palette": identity["palette"],
        })
        for row in products:
            product, _ = Product.objects.get_or_create(code=row["id"], defaults={
                "name": row["name"], "slug": row["slug"], "collection": collections[row["collectionId"]],
                "family": row["olfactoryFamily"], "notes": row["signatureNotes"], "description": row["description"],
                "editorial": {k: row[k] for k in ("scentPyramid", "personality", "mood", "occasion", "tagline", "treatmentId")},
            })
            for size, dollars, opening in zip((50, 100), DEMO_PRICES[row["id"]], (8, 4), strict=True):
                sku = f"{row['id']}-{size}"
                variant, created = Variant.objects.get_or_create(product=product, size_ml=size, defaults={
                    "sku": sku, "price_cents": dollars * 100, "stock": opening})
                if created:
                    StockAdjustment.objects.create(variant=variant, delta=opening, reason="opening", event_key=f"opening/{sku}")
        self.stdout.write("Signature Collection seed complete.")

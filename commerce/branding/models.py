from django.db import models
from django.db.models import Q


class StoreConfig(models.Model):
    objects = models.Manager()
    id = models.PositiveSmallIntegerField(primary_key=True, default=1, editable=False)
    brand_name = models.CharField(max_length=120)
    tagline = models.CharField(max_length=200)
    currency = models.CharField(max_length=3, default="USD")
    shipping_cents = models.PositiveIntegerField(default=1000)
    palette = models.JSONField()
    display_font = models.CharField(max_length=80)
    interface_font = models.CharField(max_length=80)
    revision = models.PositiveBigIntegerField(default=1, editable=False)
    assets = models.JSONField(default=dict, blank=True)
    eyebrow = models.CharField(max_length=90, default="Maison de Parfum · The Midnight Maison")
    introduction = models.CharField(
        max_length=300,
        default="Fragrance concepts shaped by shadow, texture, and the quiet rituals between day and night.",
    )
    action = models.CharField(max_length=45, default="Explore the collection")
    collection_heading = models.CharField(max_length=100, default="The Signature Collection")
    contact_email = models.EmailField(blank=True)
    instagram = models.URLField(blank=True)
    pinterest = models.URLField(blank=True)
    shipping_policy = models.TextField(max_length=2000, blank=True)
    returns_policy = models.TextField(max_length=2000, blank=True)
    privacy_policy = models.TextField(max_length=2000, blank=True)

    class Meta:
        constraints = [models.CheckConstraint(condition=Q(id=1), name="single_business_settings")]


class BrandImage(models.Model):
    """One sanitized PNG per slot. Ordinary page requests never read image bytes."""
    objects = models.Manager()
    slot = models.CharField(max_length=12, primary_key=True)
    digest = models.CharField(max_length=64)
    content = models.BinaryField()

from django.db import models
from django.db.models import Q

from commerce.branding.models import StoreConfig


class Collection(models.Model):
    code = models.CharField(max_length=64, unique=True)
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=120)
    intro = models.TextField()
    position = models.PositiveSmallIntegerField(default=0)

    def __str__(self):
        return self.name


class Product(models.Model):
    listing_order = ("collection__position", "collection__code", "position", "code")
    code = models.CharField(max_length=32, unique=True)
    collection = models.ForeignKey(Collection, on_delete=models.PROTECT)
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=120)
    family = models.CharField(max_length=100)
    notes = models.JSONField()
    description = models.TextField()
    editorial = models.JSONField()
    active = models.BooleanField(default=True)
    position = models.PositiveSmallIntegerField(default=0)


class Variant(models.Model):
    objects = models.Manager()
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    sku = models.CharField(max_length=48, unique=True)
    size_ml = models.PositiveSmallIntegerField()
    price_cents = models.PositiveIntegerField()
    stock = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)

    @classmethod
    def priced(cls):
        # A concurrent currency switch must never relabel an already-fetched amount.
        return cls.objects.annotate(currency=StoreConfig.objects.filter(pk=1).values("currency"))

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["product", "size_ml"], name="unique_product_size"),
            models.CheckConstraint(condition=Q(size_ml__in=[50, 100]), name="approved_size"),
        ]

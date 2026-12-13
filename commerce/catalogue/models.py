from django.db import models
from django.db.models import Q


class Collection(models.Model):
    code = models.CharField(max_length=64, unique=True)
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=120)
    intro = models.TextField()


class Product(models.Model):
    code = models.CharField(max_length=32, unique=True)
    collection = models.ForeignKey(Collection, on_delete=models.PROTECT)
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=120)
    family = models.CharField(max_length=100)
    notes = models.JSONField()
    description = models.TextField()
    editorial = models.JSONField()
    active = models.BooleanField(default=True)


class Variant(models.Model):
    objects = models.Manager()
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    sku = models.CharField(max_length=48, unique=True)
    size_ml = models.PositiveSmallIntegerField()
    price_cents = models.PositiveIntegerField()
    stock = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["product", "size_ml"], name="unique_product_size"),
            models.CheckConstraint(condition=Q(size_ml__in=[50, 100]), name="approved_size"),
        ]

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

    class Meta:
        constraints = [models.CheckConstraint(condition=Q(id=1), name="single_business_settings")]

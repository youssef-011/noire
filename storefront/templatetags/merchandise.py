from decimal import Decimal
from django import template
from django.contrib.staticfiles import finders
from django.templatetags.static import static
from django.utils.text import slugify

register = template.Library()


@register.filter
def money(cents):
    return format(Decimal(cents) / 100, ",.2f")


@register.simple_tag
def photograph(group, slug):
    if group in {"collections", "products"} and slug == slugify(slug):
        path = f"images/{group}/{slug}-4x5.jpg"
        if finders.find(path):
            return static(path)
    return ""

from decimal import Decimal
from django import template
from django.contrib.staticfiles import finders
from django.templatetags.static import static
from django.utils.text import slugify

register = template.Library()


@register.simple_tag(takes_context=True)
def bag_count(context):
    from commerce.orders.models import CartLine
    from django.db.models import Sum

    owner = context["request"].session.get("guest_bag")
    if not owner:
        return 0
    return CartLine.objects.filter(cart__session_key=owner, cart__closed=False).aggregate(n=Sum("quantity", default=0))["n"]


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

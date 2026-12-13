from decimal import Decimal
from django import template
from django.conf import settings
from django.templatetags.static import static

from storefront.photography import HOUSE, asset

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


@register.simple_tag(takes_context=True)
def photograph(context, placement, item):
    # Physical bottle labels belong to the original house only.
    if getattr(context.get("brand"), "brand_name", None) != HOUSE:
        return None
    photo = asset(settings.CATALOGUE_IMAGES, placement, item.slug, item.name)
    if not photo:
        return None
    sources = [(width, f"{static(path)}?v={version}") for width, path, version in photo.pop("sources")]
    photo["src"] = sources[-1][1]
    photo["srcset"] = ", ".join(f"{url} {width}w" for width, url in sources)
    return photo

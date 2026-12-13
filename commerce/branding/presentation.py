import re

from django.templatetags.static import static
from django.urls import reverse

from .models import StoreConfig

PALETTE = {"midnightNoir": "#10191C", "ivory": "#EDE7DB", "charcoal": "#24231F",
           "walnut": "#68452F", "antiqueBronze": "#B6A58E", "mutedOlive": "#4B5143"}
FONTS = ("Manrope", "Cormorant Garamond")
SOCIAL = {"instagram": "Instagram", "pinterest": "Pinterest"}
HOUSE_IMAGES = {"hero": "images/home/noire-home-hero-16x9.jpg", "favicon": "icons/n-32-dark.svg"}


def luminance(color):
    channels = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels]
    return sum(v * weight for v, weight in zip(linear, (.2126, .7152, .0722)))


def readable(palette):
    paper = luminance(palette["ivory"])
    return all((paper + .05) / (luminance(palette[key]) + .05) >= 4.5
               for key in ("midnightNoir", "charcoal", "walnut", "mutedOlive"))


def theme_colors(config):
    palette = dict(PALETTE)
    if config and isinstance(config.palette, dict):
        for key in palette:
            value = config.palette.get(key)
            if isinstance(value, str) and re.fullmatch(r"#[a-fA-F0-9]{6}", value):
                palette[key] = value
    return palette if readable(palette) else PALETTE


def bundled_image(config, slot):
    if config and config.brand_name == "NOIRÉ" and slot in HOUSE_IMAGES:
        return static(HOUSE_IMAGES[slot])
    return ""


def image_url(config, slot):
    digest = config.assets.get(slot) if config else None
    if isinstance(digest, str) and re.fullmatch("[0-9a-f]{64}", digest):
        return reverse("brand-image", args=(slot, digest))
    return bundled_image(config, slot)


def profile_url(network, url):
    return re.fullmatch(rf"https://(?:www\.)?{network}\.com/[a-zA-Z0-9_.-]+/?", url)


def brand_context(request):
    config = StoreConfig.objects.first()
    palette = theme_colors(config)
    links = [(label, getattr(config, key)) for key, label in SOCIAL.items()
             if config and profile_url(key, getattr(config, key))]
    return {"brand": config, "theme": palette,
            "images": {slot: image_url(config, slot) for slot in ("logo", "favicon", "hero")},
            "social_links": links,
            "has_information": config and (links or config.contact_email or config.shipping_policy
                                           or config.returns_policy or config.privacy_policy),
            "display": config.display_font if config and config.display_font in FONTS else "Cormorant Garamond",
            "interface": config.interface_font if config and config.interface_font in FONTS else "Manrope"}

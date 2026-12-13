import re

from .models import StoreConfig

PALETTE = {"midnightNoir": "#10191C", "ivory": "#EDE7DB", "charcoal": "#24231F",
           "walnut": "#68452F", "antiqueBronze": "#B6A58E", "mutedOlive": "#4B5143"}
FONTS = {"Manrope", "Cormorant Garamond"}


def luminance(color):
    channels = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels]
    return sum(v * weight for v, weight in zip(linear, (.2126, .7152, .0722)))


def brand_context(request):
    config = StoreConfig.objects.first()
    palette = dict(PALETTE)
    if config and isinstance(config.palette, dict):
        for key in palette:
            value = config.palette.get(key)
            if isinstance(value, str) and re.fullmatch(r"#[a-fA-F0-9]{6}", value):
                palette[key] = value
    paper = luminance(palette["ivory"])
    if any((paper + .05) / (luminance(palette[key]) + .05) < 4.5
           for key in ("midnightNoir", "charcoal", "walnut", "mutedOlive")):
        palette = PALETTE
    return {"brand": config, "theme": palette,
            "display": config.display_font if config and config.display_font in FONTS else "Cormorant Garamond",
            "interface": config.interface_font if config and config.interface_font in FONTS else "Manrope"}

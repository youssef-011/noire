"""Bounded Studio settings for a single business. Validate files before taking the write lock."""
from decimal import Decimal
from hashlib import sha256
import json

from django import forms
from django.db import transaction
from django.urls import reverse
from django.utils.crypto import salted_hmac

from commerce.branding.images import LIMITS, sanitize_png
from commerce.branding.models import BrandImage, StoreConfig
from commerce.branding.presentation import FONTS, SOCIAL, bundled_image, profile_url, readable, theme_colors
from commerce.catalogue.models import Variant
from commerce.operations import StaleWrite, require_administrator


def revision(config, variants):
    prices = [(v.pk, v.sku, v.price_cents) for v in variants]
    return salted_hmac("store-settings", json.dumps([config.revision, prices])).hexdigest()


def price_list():
    return list(Variant.priced().select_related("product").order_by("pk"))


class SettingsForm(forms.ModelForm):
    revision = forms.CharField(widget=forms.HiddenInput)
    slots = ()
    reprice = False

    class Meta:
        model = StoreConfig
        fields = ()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.variants = price_list() if self.reprice else []
        self.initial["revision"] = revision(self.instance, self.variants)
        self.images = {}
        for slot in self.slots:
            w, h, size = LIMITS[slot]
            self.fields[slot] = forms.FileField(
                required=False, widget=forms.FileInput(attrs={
                    "accept": "image/png", "data-preview": reverse("settings-preview", args=[slot]),
                }),
                help_text=f"RGB or RGBA PNG, up to {w} × {h} px and {size} MiB. "
                          + {"logo": "Use a horizontal mark.", "favicon": "Square, 16 px or larger.",
                             "hero": "16:9, subject on the right."}[slot],
            )
            if self.instance.assets.get(slot):
                label = f"Remove uploaded {slot}"
                if bundled_image(self.instance, slot):
                    label += " and restore the house original"
                self.fields["remove_" + slot] = forms.BooleanField(required=False, label=label)

    def clean(self):
        data = super().clean()
        for slot in self.slots:
            upload = data.get(slot)
            if data.get("remove_" + slot):
                if upload:
                    self.add_error(slot, "Choose either replacement or removal.")
                self.images[slot] = None
            elif upload:
                try:
                    self.images[slot] = sanitize_png(upload, slot)
                except forms.ValidationError as error:
                    self.add_error(slot, error)
        return data

    def apply(self, store):
        for field in self.Meta.fields:
            setattr(store, field, self.cleaned_data[field])
        for slot, content in self.images.items():
            if content is None:
                BrandImage.objects.filter(slot=slot).delete()
                store.assets.pop(slot, None)
            else:
                digest = sha256(content).hexdigest()
                BrandImage.objects.update_or_create(slot=slot, defaults={"digest": digest, "content": content})
                store.assets[slot] = digest

    @transaction.atomic
    def publish(self, actor):
        require_administrator(actor)
        current = StoreConfig.objects.get(pk=1)
        variants = price_list() if self.reprice else []
        if self.cleaned_data["revision"] != revision(current, variants):
            raise StaleWrite("Settings or prices changed. Reload the current values and reconcile your edits.")
        self.apply(current)
        current.revision += 1
        current.save()


COLORS = {"ivory": "Surface", "midnightNoir": "Text", "charcoal": "Secondary text",
          "walnut": "Accent", "mutedOlive": "Focus & hints", "antiqueBronze": "Decorative rule"}


class IdentityForm(SettingsForm):
    title = "Identity"
    slots = ("logo", "favicon")
    display_font = forms.ChoiceField(choices=[(font, font) for font in FONTS])
    interface_font = forms.ChoiceField(choices=[(font, font) for font in FONTS])

    class Meta(SettingsForm.Meta):
        fields = ("brand_name", "display_font", "interface_font")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        palette = theme_colors(self.instance)
        for key, label in COLORS.items():
            self.fields[key] = forms.RegexField(
                r"^#[0-9a-fA-F]{6}\Z", label=label, initial=palette[key], max_length=7,
                error_messages={"invalid": "Enter a six-digit hex color starting with #."},
            )
        self.order_fields([*self.Meta.fields, *COLORS])

    def clean(self):
        data = super().clean()
        if COLORS.keys() <= data.keys() and not readable(data):
            self.add_error("ivory", "Choose a lighter surface or darker ink, accent and focus colors. "
                                    "Each needs at least 4.5:1 against the surface.")
        return data

    def apply(self, store):
        super().apply(store)
        store.palette = {key: self.cleaned_data[key].upper() for key in COLORS}


class HomepageForm(SettingsForm):
    title = "Homepage"
    slots = ("hero",)

    class Meta(SettingsForm.Meta):
        fields = ("eyebrow", "tagline", "introduction", "action", "collection_heading")
        labels = {"eyebrow": "Opening line", "tagline": "Headline", "action": "Shop button"}
        widgets = {"introduction": forms.Textarea(attrs={"rows": 3})}


class InformationForm(SettingsForm):
    title = "Contact & policies"

    class Meta(SettingsForm.Meta):
        fields = ("contact_email", "instagram", "pinterest", "shipping_policy", "returns_policy", "privacy_policy")
        widgets = {key + "_policy": forms.Textarea(attrs={"rows": 3}) for key in ("shipping", "returns", "privacy")}
        help_texts = {"contact_email": "Use a fictional address, e.g. hello@example.com."}

    def clean(self):
        data = super().clean()
        for key in SOCIAL:
            if data.get(key) and not profile_url(key, data[key]):
                self.add_error(key, f"Use https://www.{key}.com/profile without tracking parameters.")
        return data


def amount(label, minimum):
    return forms.DecimalField(label=label, min_value=Decimal(minimum), max_value=Decimal("21474836.47"),
                              max_digits=10, decimal_places=2)


class ShippingForm(SettingsForm):
    title = "Shipping"
    shipping = amount("Flat shipping fee", "0")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["shipping"].label += f" ({self.instance.currency})"
        if not self.reprice:
            self.initial["shipping"] = Decimal(self.instance.shipping_cents) / 100

    def apply(self, store):
        super().apply(store)
        store.shipping_cents = int(self.cleaned_data["shipping"] * 100)


class CurrencyForm(ShippingForm):
    title = "Currency"
    reprice = True
    currency = forms.ChoiceField(label="New currency")
    confirm = forms.BooleanField(label="I confirm all new prices and the shipping fee.")

    class Meta(SettingsForm.Meta):
        fields = ("currency",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        current = self.instance.currency
        self.fields["currency"].choices = [("", "Choose currency")] + [
            (c, c) for c in ("USD", "EUR", "GBP") if c != current
        ]
        self.fields["shipping"].label = "New flat shipping fee"
        for v in self.variants:
            field = amount(f"{v.product.name} · {v.size_ml} ml", "0.01")
            field.help_text = f"{v.sku} · {v.currency} {Decimal(v.price_cents) / 100:.2f}"
            self.fields[f"price_{v.pk}"] = field
        self.order_fields(["currency", "shipping", *(f"price_{v.pk}" for v in self.variants), "confirm"])

    def apply(self, store):
        super().apply(store)
        for variant in self.variants:
            variant.price_cents = int(self.cleaned_data[f"price_{variant.pk}"] * 100)
        Variant.objects.bulk_update(self.variants, ["price_cents"])


EDITORS = {"identity": IdentityForm, "homepage": HomepageForm, "information": InformationForm,
           "shipping": ShippingForm, "currency": CurrencyForm}

from decimal import Decimal
import json

from django import forms
from django.utils.crypto import salted_hmac
from django.utils.text import slugify

from commerce.catalogue.models import Collection, Product, Variant
from commerce.orders.models import Status
from commerce.operations import NEXT_STATUS


class CatalogueForm(forms.ModelForm):
    revision = forms.CharField(widget=forms.HiddenInput, required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        item = self.instance
        if item.pk:
            # Include the primary key and current stored fields, never a client-supplied version.
            fields = forms.model_to_dict(item)
            digest = salted_hmac(item._meta.label, json.dumps(fields, sort_keys=True)).hexdigest()
            self.initial["revision"] = digest
            for field in ("code", "slug", "size_ml"):
                if field in self.fields:
                    self.fields[field].disabled = True

    @property
    def stale(self):
        return self.instance.pk and self.data.get("revision") != self.initial["revision"]


class CollectionForm(CatalogueForm):
    code = forms.SlugField(max_length=64, label="Collection code")

    class Meta:
        model = Collection
        fields = ("name", "code", "slug", "position", "intro")
        labels = {"intro": "Introduction", "slug": "URL slug", "position": "Display order"}
        widgets = {"intro": forms.Textarea(attrs={"rows": 3})}
        help_texts = {"position": "Lower numbers appear first on the storefront."}


class ProductForm(CatalogueForm):
    code = forms.SlugField(max_length=32, label="Product code")
    signature = forms.CharField(label="Signature notes", max_length=240,
                                help_text="Enter three notes separated by commas.")

    class Meta:
        model = Product
        fields = ("name", "code", "slug", "collection", "position", "family", "signature", "description", "active")
        labels = {"position": "Order in collection", "family": "Fragrance family",
                  "slug": "URL slug", "active": "Show on storefront"}
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["collection"].queryset = Collection.objects.order_by("position", "pk")
        if self.instance.pk:
            self.initial["signature"] = ", ".join(n["name"] for n in self.instance.notes)
        else:
            self.initial["active"] = False

    def clean_signature(self):
        names = [name.strip() for name in self.cleaned_data["signature"].split(",")]
        ids = [slugify(name, allow_unicode=True) for name in names]
        if len(names) != 3 or not all(ids) or len(set(ids)) != 3:
            raise forms.ValidationError("Enter three distinct notes.")
        return names

    def save(self, commit=True):
        product = super().save(commit=False)
        names = self.cleaned_data["signature"]
        # Existing note IDs anchor the approved scent pyramid.
        existing = product.notes or []
        product.notes = [
            {"id": existing[i]["id"] if i < len(existing) else slugify(name, allow_unicode=True), "name": name}
            for i, name in enumerate(names)
        ]
        if not product.pk:
            product.editorial = {}
        if commit:
            product.save()
        return product


class VariantForm(CatalogueForm):
    size_ml = forms.TypedChoiceField(label="Bottle size", choices=[(50, "50 ml"), (100, "100 ml")], coerce=int)
    price = forms.DecimalField(min_value=Decimal("0.01"), max_value=Decimal("21474836.47"),
                               max_digits=10, decimal_places=2)

    class Meta:
        model = Variant
        fields = ("sku", "size_ml", "price", "active")
        labels = {"sku": "SKU", "active": "Offer this size"}

    def __init__(self, *args, currency, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["price"].label = f"Unit price ({currency})"
        # A price form opened before a currency switch must not relabel an amount.
        snapshot = f"{currency}:{self.instance.product_id}:{self.initial.get('revision', '')}"
        self.initial["revision"] = salted_hmac("variant-price", snapshot).hexdigest()
        if self.instance.pk:
            self.initial["price"] = Decimal(self.instance.price_cents) / 100

    @property
    def stale(self):
        return self.data.get("revision") != self.initial["revision"]

    def clean_size_ml(self):
        size = self.cleaned_data["size_ml"]
        if Variant.objects.filter(product=self.instance.product, size_ml=size).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("This product already has that size.")
        return size

    def clean_price(self):
        price = self.cleaned_data["price"]
        self.instance.price_cents = int(price * 100)
        return price


class AdjustmentForm(forms.Form):
    revision = forms.CharField(widget=forms.HiddenInput)
    delta = forms.IntegerField(label="Change in units", min_value=-2147483647, max_value=2147483647,
                               help_text="Use a positive number to add units or a negative number to remove them.")
    note = forms.CharField(max_length=180, label="Reason", widget=forms.Textarea(attrs={"rows": 2}))


class TransitionForm(forms.Form):
    expected = forms.ChoiceField(choices=Status.choices, widget=forms.HiddenInput)
    target = forms.ChoiceField(label="New status")
    confirm = forms.BooleanField(label="I confirm this order change.")

    def __init__(self, *args, status, **kwargs):
        super().__init__(*args, **kwargs)
        self.initial["expected"] = status
        self.fields["target"].choices = [("", "Choose a status")] + [(s.value, s.label) for s in NEXT_STATUS[status]]

import unicodedata

from django.core.paginator import Paginator
from django.db.models import Count, Prefetch, Q
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_safe

from commerce.branding.models import BrandImage
from commerce.branding.images import LIMITS
from commerce.catalogue.models import Collection, Product, Variant
from commerce.orders.domain import MAX_QUANTITY


@require_safe
def information(request):
    return render(request, "storefront/information.html")


@require_safe
def brand_image(request, slot, digest):
    if slot not in LIMITS or len(digest) != 64:
        raise Http404
    image = get_object_or_404(BrandImage, slot=slot, digest=digest)
    response = HttpResponse(image.content, content_type="image/png")
    response["Cache-Control"] = "public, max-age=86400, immutable"
    response["Content-Security-Policy"] = "default-src 'none'; sandbox"
    return response


def normalize(value):
    folded = unicodedata.normalize("NFKD", value.casefold())
    return "".join(c for c in folded if c.isalnum() or c.isspace())


def public_products():
    return Product.objects.filter(active=True).select_related("collection").prefetch_related(
        Prefetch("variant_set", queryset=Variant.priced().filter(active=True).order_by("size_ml"), to_attr="sizes")
    ).order_by(*Product.listing_order)


@require_safe
def home(request):
    chapters = Collection.objects.annotate(count=Count("product", filter=Q(product__active=True))).filter(count__gt=0).order_by("position", "id")
    return render(request, "storefront/home.html", {"chapters": chapters})


@require_safe
def shop(request):
    query = request.GET.get("q", "").strip()[:120]
    collection = request.GET.get("collection", "")
    family = request.GET.get("family", "")
    products = public_products()
    if collection:
        products = products.filter(collection__slug=collection)
    if family:
        products = products.filter(family=family)
    # Search current operational values. The first release has twelve products.
    if terms := normalize(query).split():
        def matches(p):
            corpus = normalize(" ".join([p.name, *(n["name"] for n in p.notes)]))
            return all(term in corpus for term in terms)
        products = [p for p in products if matches(p)]
    page = Paginator(products, 8).get_page(request.GET.get("page"))
    for product in page.object_list:
        product.offer = min((v for v in product.sizes if v.stock), key=lambda v: v.price_cents, default=None)
    return render(request, "storefront/shop.html", {
        "page": page, "q": query, "collection": collection, "family": family,
        "chapters": Collection.objects.filter(product__active=True).distinct().order_by("position", "id"),
        "families": Product.objects.filter(active=True).values_list("family", flat=True).distinct().order_by("family"),
    })


@require_safe
def detail(request, slug):
    product = get_object_or_404(public_products(), slug=slug)
    chosen = request.GET.get("size")
    selected = next((v for v in product.sizes if str(v.size_ml) == chosen), None)
    if chosen is None:
        selected = next((v for v in product.sizes if v.stock), next(iter(product.sizes), None))
    return render(request, "storefront/detail.html", {
        "p": product, "selected": selected, "limit": min(selected.stock, MAX_QUANTITY) if selected else 0,
    })

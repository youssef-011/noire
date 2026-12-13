from functools import wraps
import logging

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.core.cache import cache
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.paginator import Paginator
from django.db import OperationalError, transaction
from django.db.models import Count, Prefetch, Q, Sum
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.cache import never_cache
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_GET, require_http_methods, require_POST

from commerce.branding.models import StoreConfig
from commerce.branding.images import LIMITS, sanitize_png
from commerce.branding.presentation import bundled_image
from commerce.catalogue.models import Collection, Product, Variant
from commerce.operations import (
    NEXT_STATUS, StaleWrite, adjust_stock, administrator, inventory_revision, require_administrator, transition_order,
)
from commerce.orders.models import Order, Status, StockAdjustment
from commerce.orders.services import CommerceError
from .forms import AdjustmentForm, CollectionForm, ProductForm, TransitionForm, VariantForm
from .settings_forms import EDITORS

logger = logging.getLogger("django.studio")


def studio_only(view):
    @never_cache
    @wraps(view)
    def protected(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("studio-login")
        if not administrator(request.user):
            raise PermissionDenied
        for key in ("pk", "product_id"):
            if key in kwargs and not 0 < kwargs[key] <= 2**63 - 1:
                raise Http404
        return view(request, *args, **kwargs)
    return protected


@never_cache
@sensitive_post_parameters("password")
@require_http_methods(["GET", "POST"])
def sign_in(request):
    if request.user.is_authenticated and administrator(request.user):
        return redirect("studio")
    form = AuthenticationForm(request, data=request.POST if request.method == "POST" else None)
    if request.method == "POST":
        # One local process. Count attempts before authentication, using the peer address.
        key = "studio-login:" + request.META.get("REMOTE_ADDR", "local")
        cache.add(key, 0, 300)
        try:
            attempts = cache.incr(key)
        except ValueError:  # Window expired between add and increment.
            cache.add(key, 1, 300)
            attempts = 1
        if attempts > 5:
            response = render(request, "studio/login.html", {"throttled": True}, status=429)
            response["Retry-After"] = "300"
            return response
        if form.is_valid() and administrator(form.get_user()):
            login(request, form.get_user())
            cache.delete(key)
            return redirect("studio")
    return render(request, "studio/login.html", {"form": form, "failed": request.method == "POST"})


@studio_only
@require_POST
def sign_out(request):
    logout(request)
    return redirect("studio-login")


@studio_only
@require_GET
def overview(request):
    variants = Variant.objects.aggregate(count=Count("id"), units=Sum("stock", default=0))
    return render(request, "studio/overview.html", {
        "section": "Overview", "products": Product.objects.count(), "variants": variants, "orders": Order.objects.count(),
        "chapters": Collection.objects.annotate(count=Count("product")).order_by("position", "id"),
        "recent": Order.objects.order_by("-created_at", "-pk")[:8],
    })


def page(request, rows):
    return Paginator(rows, 24).get_page(request.GET.get("page"))


@studio_only
@require_GET
def products(request):
    query = request.GET.get("q", "").strip()[:120]
    rows = Product.objects.select_related("collection").order_by(*Product.listing_order)
    if query:
        rows = rows.filter(Q(name__icontains=query) | Q(code__icontains=query) | Q(variant__sku__icontains=query)).distinct()
    return render(request, "studio/products.html", {
        "section": "Products", "q": query,
        "page": page(request, rows.prefetch_related(Prefetch("variant_set", queryset=Variant.priced()))),
    })


@studio_only
@require_GET
def collections(request):
    rows = Collection.objects.annotate(count=Count("product")).order_by("position", "pk")
    return render(request, "studio/collections.html", {"section": "Collections", "chapters": rows})


def catalogue_form(editor, pk, product_id, data):
    if editor is VariantForm:
        product = get_object_or_404(Product, pk=product_id)
        variant = get_object_or_404(Variant.priced(), product=product, pk=pk) if pk else Variant(product=product)
        currency = variant.currency if pk else StoreConfig.objects.get(pk=1).currency
        return editor(data, instance=variant, currency=currency)
    instance = get_object_or_404(editor.Meta.model, pk=pk) if pk else None
    return editor(data, instance=instance)


def failure(request, form, issue=None):
    if isinstance(issue, OperationalError):
        if not any(word in str(issue).lower() for word in ("locked", "busy")):
            raise issue
        form.add_error(None, "The store is busy. Retry this change shortly.")
        status = 503
    else:
        if issue:
            form.add_error(None, str(issue))
        status = 409 if isinstance(issue, StaleWrite) else 400
    logger.warning("Studio write rejected: route=%s actor=%s status=%s fields=%s",
                   request.resolver_match.url_name, request.user.pk, status, list(form.errors))
    return status


@studio_only
@require_POST
def image_preview(request, slot):
    if slot not in LIMITS or slot not in request.FILES:
        raise Http404
    try:
        content = sanitize_png(request.FILES[slot], slot)
    except ValidationError as error:
        return HttpResponse(error.messages[0], status=400, content_type="text/plain")
    return HttpResponse(content, content_type="image/png")


@studio_only
@sensitive_post_parameters()
@require_http_methods(["GET", "POST"])
def store_settings(request, panel="identity"):
    if panel not in EDITORS:
        raise Http404
    form = EDITORS[panel](request.POST if request.method == "POST" else None, request.FILES or None,
                          instance=get_object_or_404(StoreConfig, pk=1))
    status = 200
    if form.is_bound:
        if form.is_valid():
            try:
                form.publish(request.user)
            except (StaleWrite, OperationalError) as exc:
                status = failure(request, form, exc)
            else:
                logger.info("Settings saved: panel=%s actor=%s", panel, request.user.pk)
                messages.success(request, f"{form.title} saved.")
                return redirect(request.path)
        else:
            status = failure(request, form)
    return render(request, "studio/settings.html", {
        "section": "Settings", "form": form, "panel": panel, "conflict": status == 409,
        "panels": [(key, editor.title) for key, editor in EDITORS.items()],
        "originals": {slot: bundled_image(form.instance, slot) for slot in form.slots},
    }, status=status)


@studio_only
@require_http_methods(["GET", "POST"])
def catalogue_edit(request, editor, pk=None, product_id=None):
    section = "Collections" if editor is CollectionForm else "Products"
    back = reverse("studio-collections" if section == "Collections" else "studio-products")
    if product_id:
        back = reverse("product-edit", args=[product_id])
    status = 200
    if request.method == "POST":
        data = request.POST
        try:
            # Acquire SQLite's write lock before reading the revision or validating uniqueness.
            with transaction.atomic():
                require_administrator(request.user)
                form = catalogue_form(editor, pk, product_id, data)
                if form.stale:
                    raise StaleWrite("This record changed after you opened it. Reload before saving.")
                if form.is_valid():
                    item = form.save()
                else:
                    status = failure(request, form)
        except OperationalError as exc:
            form = catalogue_form(editor, pk, product_id, data)
            status = failure(request, form, exc)
        except StaleWrite as exc:
            status = failure(request, form, exc)
        if status == 200:
            messages.success(request, "Changes saved.")
            if editor is ProductForm:
                return redirect("product-edit", pk=item.pk)
            return redirect(back)
    else:
        form = catalogue_form(editor, pk, product_id, None)
    context = {
        "section": section, "form": form, "back": back, "conflict": status == 409,
        "heading": ("Edit " if pk else "New ") + editor.Meta.model._meta.verbose_name,
    }
    if editor is VariantForm:
        context["product"] = form.instance.product
    elif pk and editor is ProductForm:
        context["variants"] = Variant.priced().filter(product_id=pk).order_by("size_ml")
    elif pk:
        context["members"] = Product.objects.filter(collection_id=pk).order_by("position", "code")
    return render(request, "studio/editor.html", context, status=status)


@studio_only
@require_GET
def inventory(request):
    query = request.GET.get("q", "").strip()[:120]
    variants = Variant.objects.select_related("product").order_by("product__code", "size_ml")
    if query:
        variants = variants.filter(Q(product__name__icontains=query) | Q(sku__icontains=query))
    return render(request, "studio/inventory.html", {
        "section": "Inventory", "q": query, "page": page(request, variants),
    })


@studio_only
@require_http_methods(["GET", "POST"])
def adjustment(request, pk):
    variant = get_object_or_404(Variant.objects.select_related("product"), pk=pk)
    form = AdjustmentForm(request.POST if request.method == "POST" else None,
                          initial={"revision": inventory_revision(variant)})
    status = 200
    if form.is_bound:
        if form.is_valid():
            try:
                adjust_stock(pk, actor=request.user, **form.cleaned_data)
            except (CommerceError, OperationalError) as exc:
                status = failure(request, form, exc)
            else:
                messages.success(request, "Inventory adjusted and recorded.")
                return redirect("stock-adjust", pk=pk)
        else:
            status = failure(request, form)
    history = StockAdjustment.objects.filter(variant=variant).select_related("line__order").order_by("-pk")
    return render(request, "studio/adjustment.html", {
        "section": "Inventory", "variant": variant, "form": form, "page": page(request, history),
        "conflict": status == 409,
    }, status=status)


@studio_only
@require_GET
def orders(request):
    selected = request.GET.get("status", "")
    rows = Order.objects.order_by("-created_at", "-pk")
    if selected:
        rows = rows.filter(status=selected)
    return render(request, "studio/orders.html", {
        "section": "Orders", "selected": selected, "statuses": Status.choices, "page": page(request, rows),
    })


@studio_only
@require_http_methods(["GET", "POST"])
def order_detail(request, reference):
    order = get_object_or_404(Order, reference=reference)
    form = TransitionForm(request.POST if request.method == "POST" else None, status=order.status)
    status = 200
    if form.is_bound:
        if request.POST.get("expected") != order.status:
            status = failure(request, form, StaleWrite("The order status changed. Review the current status."))
        elif form.is_valid():
            try:
                transition_order(order.pk, order.status, form.cleaned_data["target"], request.user)
            except (CommerceError, OperationalError) as exc:
                status = failure(request, form, exc)
            else:
                messages.success(request, "Order status updated.")
                return redirect("studio-order", reference=reference)
        else:
            status = failure(request, form)
    return render(request, "studio/order.html", {
        "section": "Orders", "order": order, "form": form, "conflict": status == 409,
        "can_change": bool(NEXT_STATUS[order.status]), "can_cancel": Status.CANCELLED in NEXT_STATUS[order.status],
        "history": order.ordertransition_set.order_by("-pk"),
    }, status=status)

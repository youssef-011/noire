from functools import wraps

from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.core.cache import cache
from django.core.exceptions import PermissionDenied
from django.db.models import Count, Sum
from django.shortcuts import redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_GET, require_http_methods, require_POST

from commerce.catalogue.models import Collection, Product, Variant
from commerce.orders.models import Order


def administrator(user):
    return user.is_active and (user.is_superuser or user.is_staff and user.groups.filter(name="Studio administrators").exists())


def studio_only(view):
    @never_cache
    @wraps(view)
    def protected(request):
        if not request.user.is_authenticated:
            return redirect("studio-login")
        if not administrator(request.user):
            raise PermissionDenied
        return view(request)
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
        "overview": True, "products": Product.objects.count(), "variants": variants, "orders": Order.objects.count(),
        "chapters": Collection.objects.annotate(count=Count("product")).order_by("id"),
        "recent": Order.objects.order_by("-created_at", "-pk")[:8],
    })

from uuid import UUID, uuid4

from django.contrib import messages
from django.core import signing
from django.db import OperationalError
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET, require_http_methods, require_POST

from commerce.orders.models import Cart, Order
from commerce.orders.services import (
    CONTACTS, DESTINATIONS, CommerceError, Submission, change_bag, quote, submit,
)

TOKEN_SALT = "noire.checkout.v1"
NOTICES = {
    "add": "Added to your bag.",
    "update": "Quantity updated.",
    "remove": "Item removed.",
}


def guest(request):
    return request.session.get("guest_bag", "")


def open_cart(request):
    return Cart.objects.filter(session_key=guest(request), closed=False).first() if guest(request) else None


def busy(exc):
    if "locked" not in str(exc).lower() and "busy" not in str(exc).lower():
        raise exc


def bag_page(request, error="", status=200):
    return render(request, "storefront/bag.html", {
        "quote": quote(open_cart(request)),
        "error": error,
        "notices": messages.get_messages(request),
    }, status=status)


@never_cache
@require_GET
def bag(request):
    return bag_page(request)


@never_cache
@require_POST
def edit(request, variant_id, action):
    if action not in NOTICES or not 0 < variant_id <= 2**63 - 1:
        raise Http404
    owner = guest(request)
    if not owner:
        if action != "add":
            return bag_page(request, "This item is no longer in your bag.", 400)
        owner = uuid4().hex
    try:
        raw = request.POST.get("quantity", "")
        if action != "remove" and (not raw.isascii() or not raw.isdecimal() or len(raw) > 2):
            raise CommerceError("Enter a whole quantity from 1 to 99.")
        change_bag(owner, variant_id, action, 0 if action == "remove" else int(raw))
    except CommerceError as exc:
        return bag_page(request, str(exc), 400)
    except OperationalError as exc:
        busy(exc)
        return bag_page(request, "The store is busy. Please retry your change.", 503)
    if not guest(request):
        request.session["guest_bag"] = owner
    messages.success(request, NOTICES[action])
    return redirect("bag")


def review(request, error="", status=200, retry_token=None):
    cart = open_cart(request)
    current = quote(cart)
    token = retry_token
    if token is None and cart and current.ready:
        token = signing.dumps([cart.pk, str(uuid4()), current.digest], salt=TOKEN_SALT)
    return render(request, "storefront/checkout.html", {
        "quote": current, "token": token, "contacts": CONTACTS, "destinations": DESTINATIONS,
        "choices": request.POST, "error": error,
    }, status=status)


@never_cache
@require_http_methods(["GET", "POST"])
def checkout(request):
    if request.method == "GET":
        return review(request)
    token = request.POST.get("review", "")
    try:
        cart_id, key, digest = signing.loads(token, salt=TOKEN_SALT, max_age=3600)
    except signing.BadSignature:
        return review(request, "This review has expired or is invalid. Check your current bag before submitting.", 400)
    command = Submission(cart_id, UUID(key), digest, request.POST.get("contact", ""),
                         request.POST.get("destination", ""), request.POST.get("outcome", ""))
    try:
        order = submit(guest(request), command)
    except CommerceError as exc:
        return review(request, str(exc), 409)
    except OperationalError as exc:
        busy(exc)
        response = review(request, "The store is busy. Retry this submission.", 503, retry_token=token)
        response["Retry-After"] = "2"
        return response
    if order is None:
        return review(request, "Simulated payment declined. Your bag is available for another attempt.")
    return redirect("confirmation", reference=order.reference)


@never_cache
@require_GET
def confirmation(request, reference):
    if not guest(request):
        raise Http404
    order = get_object_or_404(Order.objects.prefetch_related("orderline_set"), reference=reference,
                              cart__session_key=guest(request), confirmed_at__isnull=False)
    return render(request, "storefront/confirmation.html", {"order": order})

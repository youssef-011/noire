from django.urls import include, path
from storefront import views
from storefront import commerce

urlpatterns = [
    path("", views.home, name="foundation"),
    path("information/", views.information, name="information"),
    path("brand/<slug:slot>/<slug:digest>.png", views.brand_image, name="brand-image"),
    path("shop/", views.shop, name="shop"),
    path("bag/", commerce.bag, name="bag"),
    path("bag/<int:variant_id>/<slug:action>/", commerce.edit, name="bag-edit"),
    path("checkout/", commerce.checkout, name="checkout"),
    path("orders/<uuid:reference>/", commerce.confirmation, name="confirmation"),
    path("fragrances/<slug:slug>/", views.detail, name="detail"),
    path("studio/", include("studio.urls")),
]

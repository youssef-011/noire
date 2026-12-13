from django.urls import path
from storefront import views
from storefront import commerce
from studio import views as studio

urlpatterns = [
    path("", views.home, name="foundation"),
    path("shop/", views.shop, name="shop"),
    path("bag/", commerce.bag, name="bag"),
    path("bag/<int:variant_id>/<slug:action>/", commerce.edit, name="bag-edit"),
    path("checkout/", commerce.checkout, name="checkout"),
    path("orders/<uuid:reference>/", commerce.confirmation, name="confirmation"),
    path("fragrances/<slug:slug>/", views.detail, name="detail"),
    path("studio/", studio.overview, name="studio"),
    path("studio/login/", studio.sign_in, name="studio-login"),
    path("studio/logout/", studio.sign_out, name="studio-logout"),
]

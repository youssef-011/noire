from django.urls import path
from . import views
from .forms import CollectionForm, ProductForm, VariantForm

urlpatterns = [
    path("", views.overview, name="studio"),
    path("login/", views.sign_in, name="studio-login"),
    path("logout/", views.sign_out, name="studio-logout"),
    path("settings/", views.store_settings, name="studio-settings"),
    path("settings/preview/<slug:slot>/", views.image_preview, name="settings-preview"),
    path("settings/<slug:panel>/", views.store_settings, name="settings-panel"),
    path("products/", views.products, name="studio-products"),
    path("products/new/", views.catalogue_edit, {"editor": ProductForm}, name="product-new"),
    path("products/<int:pk>/", views.catalogue_edit, {"editor": ProductForm}, name="product-edit"),
    path("products/<int:product_id>/variants/new/", views.catalogue_edit, {"editor": VariantForm}, name="variant-new"),
    path("products/<int:product_id>/variants/<int:pk>/", views.catalogue_edit, {"editor": VariantForm}, name="variant-edit"),
    path("collections/", views.collections, name="studio-collections"),
    path("collections/new/", views.catalogue_edit, {"editor": CollectionForm}, name="collection-new"),
    path("collections/<int:pk>/", views.catalogue_edit, {"editor": CollectionForm}, name="collection-edit"),
    path("inventory/", views.inventory, name="studio-inventory"),
    path("inventory/<int:pk>/", views.adjustment, name="stock-adjust"),
    path("orders/", views.orders, name="studio-orders"),
    path("orders/<uuid:reference>/", views.order_detail, name="studio-order"),
]

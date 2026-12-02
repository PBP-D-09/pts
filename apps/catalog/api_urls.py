from django.urls import path
from . import api_views as views
from rest_framework.authtoken import views as authtoken_views

app_name = "api"
urlpatterns = [
	path("/catalog/tenant-cuisine/", views.get_tenantCuisine_api, name="get_tenantCuisine_api"),
	path("/catalog/allergen-ingredient/", views.get_allergenIngredient_api, name="get_allergenIngredient_api"),
	path("/catalog/tenants/<int:tenant_id>/menu-item/", views.get_menuItem_api, name="get_menuItem_api"),
	path("/catalog/tenants/<int:tenant_id>/menu-category/", views.get_menuItem_api, name="get_menuItem_api"),
]
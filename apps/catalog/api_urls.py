from django.urls import path
from . import api_views as views
from rest_framework.authtoken import views as authtoken_views

app_name = "api"
urlpatterns = [
	path("catalog/tenant/", views.get_tenant_api, name="get_tenant_api"),
	path("catalog/tenant-cuisine/", views.get_tenantCuisine_api, name="get_tenantCuisine_api"),
	path("catalog/allergen-ingredient/", views.get_allergenIngredient_api, name="get_allergenIngredient_api"),
	path("catalog/tenants/<int:tenant_id>/menu-item/", views.get_menuItem_api, name="get_menuItem_api"),
	path("catalog/tenants/<int:tenant_id>/menu-category/", views.get_menuItem_api, name="get_menuItem_api"),
	path("catalog/tenants/menu-item/save/", views.manage_menuItem_api, name="add_menuItem_api"),
	path("catalog/tenants/menu-item/<uuid:item_id>/save", views.manage_menuItem_api, name="update_menuItem_api"),
	path("catalog/tenants/menu-item/<uuid:item_id>/delete", views.manage_menuItem_api, name="delete_menuItem_api"),
	path("catalog/tenants/menu-category/save/", views.manage_menuCategory_api, name="add_menuCateogry_api"),
	path("catalog/tenants/menu-category/<int:category_id>/save", views.manage_menuCategory_api, name="update_menuCategory_api"),
	path("catalog/tenants/menu-category/<int:category_id>/delete", views.manage_menuCategory_api, name="delete_menuCategory_api")
]
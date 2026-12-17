from django.urls import path
from . import api_views as views
from rest_framework.authtoken import views as authtoken_views

app_name = "api"
urlpatterns = [
	path("tenants/", views.get_tenant_api, name="get_tenant_api"),
	path("tenant-cuisine/", views.get_tenantCuisine_api, name="get_tenantCuisine_api"),
	path("allergen-ingredient/", views.get_allergenIngredient_api, name="get_allergenIngredient_api"),
	path("tenants/<int:tenant_id>/menu-item/", views.get_menuItem_api, name="get_menuItem_api"),
	path("tenants/<int:tenant_id>/menu-item/<uuid:menuItem_id>/", views.get_menuItem_api, name="get_menuItem_api"),
	path("tenants/<int:tenant_id>/menu-category/", views.get_menuCategory_api, name="get_menuCategory_api"),
	path("tenants/<int:tenant_id>/menu-category/<int:menuCategory_id>/", views.get_menuCategory_api, name="get_menuCategory_api"),
	path("tenants/menu-item/save/", views.manage_menuItem_api, name="add_menuItem_api"),
	path("tenants/menu-item/<uuid:menuItem_id>/save/", views.manage_menuItem_api, name="update_menuItem_api"),
	path("tenants/menu-item/<uuid:menuItem_id>/delete/", views.manage_menuItem_api, name="delete_menuItem_api"),
	path("tenants/menu-category/save/", views.manage_menuCategory_api, name="add_menuCateogry_api"),
	path("tenants/menu-category/<int:menuCategory_id>/save/", views.manage_menuCategory_api, name="update_menuCategory_api"),
	path("tenants/menu-category/<int:menuCategory_id>/delete/", views.manage_menuCategory_api, name="delete_menuCategory_api")
]
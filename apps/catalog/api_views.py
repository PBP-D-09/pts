from django.shortcuts import get_object_or_404
from apps.accounts.models import Tenant
from apps.accounts.serializers import TenantSerializer
from rest_framework import status
from rest_framework.authentication import TokenAuthentication, SessionAuthentication
from rest_framework.response import Response
from rest_framework.decorators import (
    api_view,
    authentication_classes,
    permission_classes,
)
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from . import models
from . import serializers
from apps.accounts.permissions import IsTenant

@api_view(["GET"])
@permission_classes([AllowAny])
def get_tenant_api(request, tenant_id=None):
	tenants = Tenant.objects.all()

	if tenant_id:
		tenant = get_object_or_404(tenants, pk=tenant_id)
		serializer = TenantSerializer(tenant, context={"request": request})
		return Response(serializer.data)

	serializer = TenantSerializer(tenants, many=True, context={"request": request})
	return Response(serializer.data)

@api_view(["GET"])
@permission_classes([AllowAny])
def get_tenantCuisine_api(request):
	tenantCuisines = models.TenantCuisine.objects.all()
	serializer = serializers.TenantCuisineSerializer(tenantCuisines, many=True, context={"request": request})
	return Response(serializer.data)

@api_view(["GET"])
@permission_classes([AllowAny])
def get_allergenIngredient_api(request):
	allergenIngredients = models.AllergenIngredient.objects.all()
	serializer = serializers.AllergenIngredientSerializer(allergenIngredients, many=True, context={"request": request})
	return Response(serializer.data)

@api_view(["GET"])
@authentication_classes([SessionAuthentication])
def get_menuItem_api(request, tenant_id, menuItem_id=None):

	menuItems = models.MenuItem.objects.filter(tenantId = tenant_id)

	if menuItem_id:
		menuItem = get_object_or_404(menuItems, id=menuItem_id)
		serializer = serializers.MenuItemSerializer(menuItem, context={"request": request})
		return Response(serializer.data)

	serializer = serializers.MenuItemSerializer(menuItems, many=True, context={"request": request})
	return Response(serializer.data)

@api_view(["GET"])
@authentication_classes([SessionAuthentication])
def get_menuCategory_api(request, tenant_id, menuCategory_id=None):

	menuCategories = models.MenuCategory.objects.filter(tenantId = tenant_id)
	
	if menuCategory_id:
		menuCategory = get_object_or_404(menuCategories, id=menuCategory_id)
		serializer = serializers.MenuCategorySerializer(menuCategory, context={"request": request})
		return Response(serializer.data)

	serializer = serializers.MenuCategorySerializer(menuCategories, many=True, context={"request": request})
	return Response(serializer.data)

@api_view(["POST", "PATCH", "DELETE"])
@permission_classes([IsTenant])
def manage_menuItem_api(request, menuItem_id=None):
	if request.method == "POST":
		serializer = serializers.MenuItemSerializer(data=request.data, context={"request": request})
		serializer.is_valid(raise_exception=True)
		serializer.save()
		return Response(serializer.data, status=status.HTTP_201_CREATED)

	menuItem = get_object_or_404(models.MenuItem, pk=menuItem_id)

	if request.method == "PATCH":
		serializer = serializers.MenuItemSerializer(
			menuItem, data=request.data,
			partial=request.method == "PATCH",
			context={"request": request},
		)
		serializer.is_valid(raise_exception=True)
		serializer.save()
		return Response(serializer.data)

	menuItem.delete()
	return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(["POST", "PATCH", "DELETE"])
@permission_classes([IsTenant])
def manage_menuCategory_api(request, menuCategory_id=None):
	if request.method == "POST":
		serializer = serializers.MenuCategorySerializer(data=request.data, context={"request": request})
		serializer.is_valid(raise_exception=True)
		serializer.save()
		return Response(serializer.data, status=status.HTTP_201_CREATED)

	menuItem = get_object_or_404(models.MenuCategory, pk=menuCategory_id)

	if request.method == "PATCH":
		serializer = serializers.MenuCategorySerializer(
			menuItem, data=request.data,
			partial=request.method == "PATCH",
			context={"request": request},
		)
		serializer.is_valid(raise_exception=True)
		serializer.save()
		return Response(serializer.data)

	menuItem.delete()
	return Response(status=status.HTTP_204_NO_CONTENT)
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

@api_view(["GET"])
def get_tenantCuisine_api(request):
	tenantCuisines = models.TenantCuisine.objects.all()
	serializer = serializers.TenantCuisineSerializer(tenantCuisines, many=True, context={"request": request})
	return Response(serializer.data)

@api_view(["GET"])
def get_allergenIngredient_api(request):
	allergenIngredients = models.AllergenIngredient.objects.all()
	serializer = serializers.TenantCuisineSerializer(allergenIngredients, many=True, context={"request": request})
	return Response(serializer.data)

@api_view(["GET"])
@authentication_classes([SessionAuthentication])
def get_menuItem_api(request, tenant_id):
	menuItems = models.MenuItem.objects.filter(tenantId = tenant_id)
	serializer = serializers.MenuItemSerializer(menuItems, many=True, context={"request": request})
	return Response(serializer.data)

@api_view(["GET"])
@authentication_classes([SessionAuthentication])
def get_menuCategory_api(request, tenant_id):
	menuCategories = models.MenuCategory.objects.filter(tenantId = tenant_id)
	serializer = serializers.MenuCategorySerializer(menuCategories, many=True, context={"request": request})
	return Response(serializer.data)
from rest_framework import serializers
from . import models

class MenuItemSerializer(serializers.ModelSerializer):
	class Meta:
		model = models.MenuItem
		fields = [
			"id", "tenantId", "name",
			"description", "photo", "category",
			"allergen_info", "vegetarian", "price"
		]
		read_only_fields = ["id"]

class MenuCategorySerializer(serializers.ModelSerializer):
	class Meta:
		model = models.MenuCategory
		fields = [
			"id", "tenantId", "name"
		]
		read_only_fields = ["id"]

class AllergenIngredientSerializer(serializers.ModelSerializer):
	class Meta:
		model: models.AllergenIngredient
		fields = [
			"name"
		]

class TenantCuisineSerializer(serializers.ModelSerializer):
	class Meta:
		model: models.TenantCuisine
		fields = [
			"name"
		]
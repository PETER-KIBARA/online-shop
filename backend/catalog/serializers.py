from rest_framework import serializers
from .models import Category, Product, ProductSKU, ProductImage


class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ["id", "url", "alt_text", "order"]


class ProductSKUSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)

    class Meta:
        model = ProductSKU
        fields = [
            "id",
            "sku_code",
            "price",
            "currency",
            "stock",
            "attributes",
            "images",
        ]


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "parent"]


class ProductSerializer(serializers.ModelSerializer):
    skus = ProductSKUSerializer(many=True, read_only=True)
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        source="category", queryset=Category.objects.all(), write_only=True
    )

    class Meta:
        model = Product
        fields = [
            "id",
            "title",
            "description",
            "category",
            "category_id",
            "created_at",
            "updated_at",
            "skus",
        ]



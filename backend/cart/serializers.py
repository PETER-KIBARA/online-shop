from rest_framework import serializers
from .models import CartItem
from catalog.serializers import ProductSKUSerializer


class CartItemSerializer(serializers.ModelSerializer):
    sku_detail = ProductSKUSerializer(source="sku", read_only=True)

    class Meta:
        model = CartItem
        fields = ["id", "sku", "sku_detail", "quantity", "added_at"]



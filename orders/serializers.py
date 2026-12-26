from rest_framework import serializers

from orders.models import Orders, CartItems, Cart, OrderItems
from accounts.models import CustomUser
from catalog.models import Product, ProductVariant


class CartItemsSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItems
        fields =['id','variant','quantity']

    def validate_quantity(self, value):
        if value < 1:
            raise serializers.ValidationError('Quantity must be at least 1')
        return value

class CartSerializer(serializers.ModelSerializer):
    items = CartItemsSerializer(many=True,read_only=True)
    class Meta:
        model = Cart
        fields=['id','customer','created_at','items']
        read_only_fields =['customer','created_at']

class OderItemsSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItems
        fields =['id','quantity','price']
        read_only_fields =['id','price']

    def validate_quantity(self, value):
        if value<=0:
            raise serializers.ValidationError('Quantity must be greater than 0')
        return value

class OrdersSerializer(serializers.ModelSerializer):
    items = OderItemsSerializer(many=True,read_only=True)
    class Meta:
        model = Orders
        fields =['id','customer','total_price','status','created_at','items']
        read_only_fields =['id','customer','total_price','status','created_at']
    def validate_items(self, value):
        if not value:
            raise serializers.ValidationError('Order must contain at least one item')
        return value




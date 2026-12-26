from operator import itemgetter

from rest_framework import serializers

from catalog import models
from catalog.models import   Category, Product, ProductColor, ProductSize, ProductVariant, \
    Discount, Reviews, Banners
from accounts.models import CustomUser


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

    def validate_name(self, value):
        if len(value) != 3:
            raise serializers.ValidationError('Name must be 3 characters')


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError('Price must be greater than zero')


class ProductColorSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductColor
        fields = '__all__'

    def validate_color_code(self, value):
        if len(value) != 7:
            raise serializers.ValidationError('Code must be 7 digits')
        return value


class ProductSizeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductSize
        fields = '__all__'


class ProductVariantSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductVariant
        fields = ['product', 'stock']

    def validate_stock(self, value):
        if value <= 0:
            raise serializers.ValidationError('Stock must be greater than zero')
        return value


class DiscountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Discount
        fields = '__all__'

    def validate_percentage(self, value):
        if value < 1 or value > 100:
            raise serializers.ValidationError('Percentage must be between 1 and 100')
        return value


class ReviewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reviews
        fields = ['customer', 'product']


class BannersSerializer(serializers.ModelSerializer):
    class Meta:
        model = Banners
        fields = ['title', 'link']

    def validate_title(self, value):
        if not value.strip():
            raise serializers.ValidationError('Title cannot be blank')
        return value



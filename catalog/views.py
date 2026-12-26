from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAdminUser

from catalog.models import Category, Product, Discount, Banners, Reviews, ProductVariant, ProductSize, \
    ProductColor
from catalog.serializers import CategorySerializer, ProductSerializer, ProductColorSerializer, ProductSizeSerializer, \
    ProductVariantSerializer, DiscountSerializer, BannersSerializer, ReviewsSerializer


class PublicReadAdminWriteViewSet(viewsets.ModelViewSet):
    def get_permissions(self):
        if self.request.method in ('GET', 'HEAD', 'OPTIONS'):
            return [AllowAny()]
        return [IsAdminUser()]


class CategoryViewSet(PublicReadAdminWriteViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ProductViewSet(PublicReadAdminWriteViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ProductColorViewSet(PublicReadAdminWriteViewSet):
    queryset = ProductColor.objects.all()
    serializer_class = ProductColorSerializer


class ProductSizeViewSet(PublicReadAdminWriteViewSet):
    queryset = ProductSize.objects.all()
    serializer_class = ProductSizeSerializer


class ProductVariantViewSet(PublicReadAdminWriteViewSet):
    queryset = ProductVariant.objects.all()
    serializer_class = ProductVariantSerializer


class DiscountViewSet(PublicReadAdminWriteViewSet):
    queryset = Discount.objects.all()
    serializer_class = DiscountSerializer


class BannersViewSet(PublicReadAdminWriteViewSet):
    queryset = Banners.objects.all()
    serializer_class = BannersSerializer


class ReviewsViewSet(PublicReadAdminWriteViewSet):
    queryset = Reviews.objects.all()
    serializer_class = ReviewsSerializer

    def get_permissions(self):
        if self.request.method in ('GET', 'HEAD', 'OPTIONS'):
            return [AllowAny()]
        return [IsAdminUser()]



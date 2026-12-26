from django.urls import path, include
from rest_framework.routers import DefaultRouter

from catalog.views import  CategoryViewSet, ProductViewSet, ProductColorViewSet, ProductSizeViewSet, \
    ProductVariantViewSet, DiscountViewSet, ReviewsViewSet, BannersViewSet

router = DefaultRouter()

router.register(r'categories', CategoryViewSet)
router.register(r'products', ProductViewSet)
router.register(r'colors', ProductColorViewSet)
router.register(r'sizes', ProductSizeViewSet)
router.register(r'variants', ProductVariantViewSet)
router.register(r'discounts', DiscountViewSet)
router.register(r'reviews', ReviewsViewSet)
router.register(r'banners', BannersViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

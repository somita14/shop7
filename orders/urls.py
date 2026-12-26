from rest_framework.routers import DefaultRouter

from orders.views import CartViewSet, CartItemsViewSet ,OrdersViewSet

router = DefaultRouter()

router.register(r'cart', CartViewSet, basename='cart')
router.register(r'cart-items', CartItemsViewSet, basename='cart-item')
router.register(r'orders', OrdersViewSet, basename='orders')
urlpatterns = router.urls

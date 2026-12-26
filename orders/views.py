from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import Cart, CartItems, Orders
from orders.serializers import CartSerializer, OrdersSerializer, CartItemsSerializer


class CartViewSet(viewsets.ModelViewSet):
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Cart.objects.filter(customer=self.request.user)

    def perform(self, serializer):
        serializer.save(customer=self.request.user)


class CartItemsViewSet(viewsets.ModelViewSet):
    serializer_class = CartItemsSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CartItems.objects.filter(cart__customer=self.request.user)

    def perform_create(self, serializer):
        cart, created = Cart.objects.get_or_create(customer=self.request.user)
        serializer.save(cart=cart)


class OrdersViewSet(viewsets.ModelViewSet):
    serializer_class = OrdersSerializer
    permission_classes = [IsAuthenticated]


    def get_queryset(self):
        return Orders.objects.filter(customer=self.request.user)


    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)

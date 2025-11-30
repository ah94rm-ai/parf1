from django.utils import timezone
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Order
from .serializers import (
    OrderSerializer, OrderConfirmationSerializer, ShipOrderSerializer, DeliverOrderSerializer
)
from .permissions import IsSeller, IsConfirmer, IsShipping
from users.models import SellerProfile
from accounting.models import AccountingEntry

class OrderListCreateView(generics.ListCreateAPIView):
    """
    API view for sellers to list and create their orders.
    """
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, IsSeller]

    def get_queryset(self):
        # Sellers should only see their own orders
        seller_profile = SellerProfile.objects.get(user=self.request.user)
        return Order.objects.filter(seller=seller_profile)

    def perform_create(self, serializer):
        # Automatically associate the order with the logged-in seller
        seller_profile = SellerProfile.objects.get(user=self.request.user)
        serializer.save(seller=seller_profile, status='pending_confirmation')

class PendingConfirmationOrderListView(generics.ListAPIView):
    """
    API view for confirmers to list orders pending confirmation.
    """
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, IsConfirmer]

    def get_queryset(self):
        return Order.objects.filter(status='pending_confirmation')

class OrderConfirmationView(generics.UpdateAPIView):
    """
    API view for a confirmer to update the status of an order.
    """
    queryset = Order.objects.all()
    serializer_class = OrderConfirmationSerializer
    permission_classes = [IsAuthenticated, IsConfirmer]

    def update(self, request, *args, **kwargs):
        order = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        new_status = serializer.validated_data['status']

        if new_status == 'confirmed':
            order.status = 'confirmed'
            order.confirmed_by = request.user
            order.confirmed_at = timezone.now()
            # Create the accounting entry
            AccountingEntry.objects.create(
                order=order,
                amount_collected=order.seller_price,
                platform_income=order.platform_take,
                seller_payable=order.seller_profit
            )
        elif new_status == 'unreachable':
            order.confirmation_attempts += 1
            if order.confirmation_attempts >= 3:
                order.status = 'cancelled'
        elif new_status == 'refused':
            order.status = 'cancelled'

        order.save()
        return Response(OrderSerializer(order).data, status=status.HTTP_200_OK)

class ConfirmedOrderListView(generics.ListAPIView):
    """
    API view for the shipping team to list confirmed orders ready for shipping.
    """
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, IsShipping]

    def get_queryset(self):
        return Order.objects.filter(status='confirmed')

class ShipOrderView(generics.UpdateAPIView):
    """
    API view to mark an order as shipped and add a tracking number.
    """
    queryset = Order.objects.all()
    serializer_class = ShipOrderSerializer
    permission_classes = [IsAuthenticated, IsShipping]

    def update(self, request, *args, **kwargs):
        order = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        order.tracking_number = serializer.validated_data['tracking_number']
        order.status = 'shipped'
        order.save()
        return Response(OrderSerializer(order).data, status=status.HTTP_200_OK)

class DeliverOrderView(generics.UpdateAPIView):
    """
    API view to mark an order as delivered.
    """
    queryset = Order.objects.all()
    serializer_class = DeliverOrderSerializer
    permission_classes = [IsAuthenticated, IsShipping]

    def update(self, request, *args, **kwargs):
        order = self.get_object()
        order.status = 'delivered'
        order.save()
        return Response(OrderSerializer(order).data, status=status.HTTP_200_OK)

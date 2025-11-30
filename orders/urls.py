from django.urls import path
from .views import (
    OrderListCreateView,
    PendingConfirmationOrderListView,
    OrderConfirmationView,
    ConfirmedOrderListView,
    ShipOrderView,
    DeliverOrderView
)

urlpatterns = [
    # Seller endpoints
    path('', OrderListCreateView.as_view(), name='order-list-create'),

    # Confirmer endpoints
    path('pending-confirmation/', PendingConfirmationOrderListView.as_view(), name='pending-confirmation-list'),
    path('<int:pk>/confirm/', OrderConfirmationView.as_view(), name='order-confirmation'),

    # Shipping endpoints
    path('confirmed/', ConfirmedOrderListView.as_view(), name='confirmed-order-list'),
    path('<int:pk>/ship/', ShipOrderView.as_view(), name='ship-order'),
    path('<int:pk>/deliver/', DeliverOrderView.as_view(), name='deliver-order'),
]

from django.urls import path
from .views import DashboardView, SellerDashboardView, ConfirmerDashboardView, ShippingDashboardView, AccountingDashboardView, CreateOrderView

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('dashboard/seller/', SellerDashboardView.as_view(), name='seller-dashboard'),
    path('dashboard/confirmer/', ConfirmerDashboardView.as_view(), name='confirmer-dashboard'),
    path('dashboard/shipping/', ShippingDashboardView.as_view(), name='shipping-dashboard'),
    path('dashboard/accounting/', AccountingDashboardView.as_view(), name='accounting-dashboard'),
    path('orders/create/', CreateOrderView.as_view(), name='create-order'),
]

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import RedirectView, TemplateView
from django.urls import reverse
from django.utils import timezone
from datetime import timedelta
from orders.models import Order
from users.models import SellerProfile
from accounting.models import AccountingEntry
from catalog.models import Product

class DashboardView(LoginRequiredMixin, RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        if self.request.user.groups.filter(name='Seller').exists():
            return reverse('seller-dashboard')
        elif self.request.user.groups.filter(name='Confirmer').exists():
            return reverse('confirmer-dashboard')
        elif self.request.user.groups.filter(name='Shipping/Logistics').exists():
            return reverse('shipping-dashboard')
        elif self.request.user.groups.filter(name='Accounting').exists():
            return reverse('accounting-dashboard')
        else:
            # Default redirect for other users (e.g., admins, supervisors)
            return reverse('admin:index')

class SellerDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'seller_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            seller_profile = SellerProfile.objects.get(user=self.request.user)
            context['orders'] = Order.objects.filter(seller=seller_profile).order_by('-created_at')
        except SellerProfile.DoesNotExist:
            context['orders'] = []
        return context

class CreateOrderView(LoginRequiredMixin, TemplateView):
    template_name = 'create_order.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['products'] = Product.objects.filter(available=True)
        return context

class ConfirmerDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'confirmer_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['orders'] = Order.objects.filter(status='pending_confirmation').order_by('created_at')
        return context

class ShippingDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'shipping_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['orders'] = Order.objects.filter(status='confirmed').order_by('confirmed_at')
        return context

class AccountingDashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'accounting_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        seven_days_ago = timezone.now() - timedelta(days=7)
        context['entries'] = AccountingEntry.objects.filter(
            paid_to_seller=False,
            order__status='delivered',
            order__updated_at__lte=seven_days_ago
        )
        return context

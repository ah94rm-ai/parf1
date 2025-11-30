from django.db import models
from django.conf import settings
from catalog.models import Product
from users.models import SellerProfile

class Order(models.Model):
    STATUS = (
        ('draft', 'Draft'),
        ('created', 'Created'),
        ('pending_confirmation', 'Pending Confirmation'),
        ('confirmed', 'Confirmed'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
        ('returned', 'Returned'),
    )

    seller = models.ForeignKey(SellerProfile, on_delete=models.CASCADE, related_name='orders')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)

    # Customer info (entered by seller)
    customer_name = models.CharField(max_length=255)
    customer_phone = models.CharField(max_length=32)
    customer_address = models.TextField()
    city = models.CharField(max_length=128)

    # Pricing snapshot (store at order time)
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    confirmation_fee = models.DecimalField(max_digits=10, decimal_places=2)
    shipping_fee = models.DecimalField(max_digits=10, decimal_places=2)
    seller_price = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(max_length=32, choices=STATUS, default='created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # confirmation info
    confirmed_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    confirmed_at = models.DateTimeField(null=True, blank=True)

    # toggling between internal and seller-assigned confirmers
    confirmer_type = models.CharField(max_length=32, default='internal')

    # shipping/track
    tracking_number = models.CharField(max_length=128, blank=True)
    confirmation_attempts = models.PositiveIntegerField(default=0)

    class Meta:
        indexes = [models.Index(fields=['status', 'created_at'])]

    @property
    def min_total(self):
        return self.base_price + self.confirmation_fee + self.shipping_fee

    @property
    def seller_profit(self):
        return self.seller_price - self.min_total

    @property
    def platform_take(self):
        return self.min_total

from django.db import models
from orders.models import Order

class AccountingEntry(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    amount_collected = models.DecimalField(max_digits=10, decimal_places=2)
    platform_income = models.DecimalField(max_digits=10, decimal_places=2)
    seller_payable = models.DecimalField(max_digits=10, decimal_places=2)
    paid_to_seller = models.BooleanField(default=False)
    paid_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Entry for Order {self.order.id}"

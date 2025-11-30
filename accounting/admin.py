from django.contrib import admin
from .models import AccountingEntry

@admin.register(AccountingEntry)
class AccountingEntryAdmin(admin.ModelAdmin):
    list_display = ('order', 'amount_collected', 'platform_income', 'seller_payable', 'paid_to_seller', 'paid_at')
    list_filter = ('paid_to_seller',)
    search_fields = ('order__id',)

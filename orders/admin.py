from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'seller', 'customer_name', 'status', 'created_at')
    list_filter = ('status', 'city', 'created_at')
    search_fields = ('customer_name', 'customer_phone', 'seller__user__username')
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)

from django.contrib import admin
from .models import AuditLog

@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'order', 'action', 'timestamp')
    list_filter = ('user', 'action', 'timestamp')
    search_fields = ('user__username', 'order__id')
    date_hierarchy = 'timestamp'

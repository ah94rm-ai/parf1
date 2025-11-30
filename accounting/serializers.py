from rest_framework import serializers
from .models import AccountingEntry

class AccountingEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = AccountingEntry
        fields = (
            'id', 'order', 'amount_collected', 'platform_income',
            'seller_payable', 'paid_to_seller', 'paid_at'
        )
        read_only_fields = ('paid_at',)

class MarkAsPaidSerializer(serializers.Serializer):
    pass # No input needed, just a status change

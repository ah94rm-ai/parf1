from rest_framework import serializers
from .models import Order
from catalog.models import Product

class OrderSerializer(serializers.ModelSerializer):
    seller_profit = serializers.ReadOnlyField()

    class Meta:
        model = Order
        fields = (
            'id', 'product', 'quantity', 'customer_name', 'customer_phone',
            'customer_address', 'city', 'seller_price', 'status', 'created_at',
            'seller_profit'
        )
        read_only_fields = ('status', 'created_at')

    def validate(self, attrs):
        product = attrs.get('product')
        seller_price = attrs.get('seller_price')

        # For now, we use the default shipping fee. This can be expanded later.
        shipping_fee = product.default_shipping_fee

        min_total = product.base_price + product.confirmation_fee + shipping_fee

        if seller_price < min_total:
            raise serializers.ValidationError({
                'seller_price': f'The seller price must be at least {min_total}.'
            })

        # Add the pricing snapshot to the validated data
        attrs['base_price'] = product.base_price
        attrs['confirmation_fee'] = product.confirmation_fee
        attrs['shipping_fee'] = shipping_fee

        return attrs

    def create(self, validated_data):
        # The 'seller' will be added in the view's perform_create method
        order = Order.objects.create(**validated_data)
        return order

class OrderConfirmationSerializer(serializers.Serializer):
    STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('unreachable', 'Unreachable'),
        ('refused', 'Refused'),
    ]
    status = serializers.ChoiceField(choices=STATUS_CHOICES)

class ShipOrderSerializer(serializers.Serializer):
    tracking_number = serializers.CharField(max_length=128)

class DeliverOrderSerializer(serializers.Serializer):
    pass # No input needed, just a status change

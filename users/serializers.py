from django.contrib.auth.models import Group
from rest_framework import serializers
from .models import User, SellerProfile

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'password', 'email', 'first_name', 'last_name')

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        SellerProfile.objects.create(user=user)
        try:
            seller_group = Group.objects.get(name='Seller')
            user.groups.add(seller_group)
        except Group.DoesNotExist:
            # This is a fallback in case the setup_groups command hasn't been run
            # In a real application, you'd want to handle this more robustly
            pass
        return user

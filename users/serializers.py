from django.contrib.auth.models import Group
from rest_framework import serializers
from .models import User, SellerProfile

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)
    phone = serializers.CharField(write_only=True, required=False, allow_blank=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password', 'confirm_password', 'phone')

    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError("Passwords do not match.")
        return data

    def create(self, validated_data):
        phone_number = validated_data.pop('phone', None)
        validated_data.pop('confirm_password')

        user_data = {key: validated_data[key] for key in ('username', 'email', 'first_name', 'last_name', 'password')}
        user = User.objects.create_user(**user_data)

        SellerProfile.objects.create(user=user, phone=phone_number)

        try:
            seller_group = Group.objects.get(name='Seller')
            user.groups.add(seller_group)
        except Group.DoesNotExist:
            # This is a fallback in case the setup_groups command hasn't been run
            # In a real application, you'd want to handle this more robustly
            pass
        return user

class UserDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')

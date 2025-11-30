from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, SellerProfile

class SellerProfileInline(admin.StackedInline):
    model = SellerProfile
    can_delete = False
    verbose_name_plural = 'Seller Profiles'

class CustomUserAdmin(UserAdmin):
    inlines = (SellerProfileInline, )

admin.site.register(User, CustomUserAdmin)
admin.site.register(SellerProfile)

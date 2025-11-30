from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings
from catalog.models import Store


class User(AbstractUser):
    pass

class SellerProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    store = models.ForeignKey(Store, null=True, blank=True, on_delete=models.SET_NULL)
    phone = models.CharField(max_length=32, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.user.username

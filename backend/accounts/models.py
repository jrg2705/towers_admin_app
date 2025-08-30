from django.contrib.auth.models import AbstractUser
from django.db import models

class UserProfile(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, null=True)
    is_manager = models.BooleanField(default=False)  # administrador de torre
    estate = models.ForeignKey("estates.Estate", on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.username
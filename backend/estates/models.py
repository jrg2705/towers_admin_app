from django.db import models
from django.conf import settings

class Estate(models.Model):
    name = models.CharField(max_length=255)
    address = models.TextField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    header_image = models.ImageField(upload_to='estate_headers/', blank=True, null=True)
    location_map = models.TextField(blank=True, null=True)  # For map embed code
    supervisor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='supervised_estates'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Apartment(models.Model):
    estate = models.ForeignKey(Estate, on_delete=models.CASCADE, related_name="apartments")
    number = models.CharField(max_length=20)
    floor = models.IntegerField()
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='owned_apartments'
    )
    resident = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="resident_of"
    )

    def __str__(self):
        return f"{self.estate.name} - Apt {self.number}"
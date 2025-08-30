from django.db import models
from django.conf import settings
from estates.models import Estate

class Amenity(models.Model):
    estate = models.ForeignKey(Estate, on_delete=models.CASCADE, related_name="amenities")
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} - {self.estate.name}"


class Booking(models.Model):
    amenity = models.ForeignKey(Amenity, on_delete=models.CASCADE, related_name="bookings")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="bookings")
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.amenity.name} reserved by {self.user}"

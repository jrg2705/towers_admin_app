from django.db import models
from django.conf import settings
from estates.models import Estate

class MaintenanceRequest(models.Model):
    estate = models.ForeignKey(Estate, on_delete=models.CASCADE, related_name="maintenance_requests")
    resident = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=[("pending", "Pending"), ("in_progress", "In Progress"), ("completed", "Completed")],
        default="pending"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.estate.name}"

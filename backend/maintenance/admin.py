from django.contrib import admin
from .models import MaintenanceRequest

@admin.register(MaintenanceRequest)
class MaintenanceRequestAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "resident", "estate", "status", "created_at")
    list_filter = ("status", "created_at", "estate")
    search_fields = ("title", "resident__username", "estate__name")
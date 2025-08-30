from django.contrib import admin
from .models import RentalContract


@admin.register(RentalContract)
class RentalContractAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "apartment",
        "owner",
        "tenant_name",
        "start_date",
        "end_date",
        "rent_amount",
        "maintenance_paid_by_tenant",
    )
    search_fields = ("tenant_name", "tenant_email", "apartment__number", "owner__username")
    list_filter = ("maintenance_paid_by_tenant", "start_date", "end_date")

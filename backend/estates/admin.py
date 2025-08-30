from django.contrib import admin
from .models import Estate, Apartment

@admin.register(Estate)
class EstateAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "address", "supervisor")
    search_fields = ("name", "address")


@admin.register(Apartment)
class ApartmentAdmin(admin.ModelAdmin):
    list_display = ("id", "number", "resident", "estate")
    list_filter = ("estate",)
    search_fields = ("number", "resident__username")

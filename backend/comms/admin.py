from django.contrib import admin
from .models import Announcement, Message

@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "estate", "created_at")
    search_fields = ("title", "estate__name")
    list_filter = ("created_at",)

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ("id", "sender", "receiver", "created_at")
    search_fields = ("content", "sender__username", "receiver__username")
    list_filter = ("created_at",)

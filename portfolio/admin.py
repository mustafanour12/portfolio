from django.contrib import admin

from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    """Admin configuration for reviewing visitor contact messages."""

    list_display = ("sender_name", "sender_email", "subject", "created_at")
    search_fields = ("sender_name", "sender_email", "subject", "message")
    readonly_fields = ("created_at",)

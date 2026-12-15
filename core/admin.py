from django.contrib import admin

from .models import FAQ, ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "subject", "created", "is_read")
    list_filter = ("is_read", "created")
    search_fields = ("name", "phone", "subject", "message")
    list_editable = ("is_read",)


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ("question", "order", "is_active")
    list_editable = ("order", "is_active")

from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "full_name",
        "phone",
        "status",
        "created_at",
    )
    list_filter = ("status",)
    search_fields = ("full_name", "phone", "email")
    readonly_fields = ("created_at",)

    fieldsets = (
        ("Клиент", {
            "fields": ("full_name", "phone", "email"),
        }),
        ("Детали заявки", {
            "fields": (
                "address",
                "desired_dt",
                "service",
                "is_other_service",
                "other_service_text",
                "pay_type",
            ),
        }),
        ("Статус", {
            "fields": ("status", "cancel_reason"),
        }),
        ("Система", {
            "fields": ("user", "created_at"),
        }),
    )

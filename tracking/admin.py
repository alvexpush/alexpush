from django.contrib import admin
from .models import Shipment


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = (
        "tracking_number",
        "shipper_full_name",
        "shipper_country",       # ✅ NEW
        "receiver_full_name",
        "receiver_country",      # ✅ NEW
        "status",
        "created_at",
    )
    list_filter = (
        "status",
        "shipper_city",
        "receiver_city",
        "shipper_country",       # ✅ NEW
        "receiver_country",      # ✅ NEW
    )
    search_fields = (
        "tracking_number",
        "shipper_full_name",
        "receiver_full_name",
        "shipper_country",       # ✅ NEW
        "receiver_country",      # ✅ NEW
    )

    fieldsets = (
        ("Shipper Information", {
            "fields": (
                "shipper_full_name",
                "shipper_city",
                "shipper_country",   # ✅ NEW
                "shipper_address",
                "shipper_email",
            )
        }),
        ("Receiver Information", {
            "fields": (
                "receiver_full_name",
                "receiver_city",
                "receiver_country",  # ✅ NEW
                "receiver_address",
                "receiver_email",
            )
        }),
        ("Shipment Details", {
            "fields": (
                "package_description",
                "weight",
                "price",
                "amount_due",
                "transit_point",
                "departure_datetime",
                "expected_arrival_datetime",
                "status",
            )
        }),
        ("Tracking Info", {
            "fields": ("tracking_number", "created_at")
        }),
    )

    readonly_fields = ("created_at",)

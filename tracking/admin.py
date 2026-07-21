from django.contrib import admin
from django.utils.html import format_html

from .models import Shipment, ShipmentPhoto


class ShipmentPhotoInline(admin.TabularInline):
    model = ShipmentPhoto
    extra = 3
    fields = ("preview", "image", "caption")
    readonly_fields = ("preview",)

    @admin.display(description="Preview")
    def preview(self, photo):
        if photo.pk and photo.image:
            return format_html(
                '<img src="{}" alt="" style="width:90px;height:64px;object-fit:cover;border-radius:8px">',
                photo.image.url,
            )
        return "—"


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = (
        "tracking_number", "shipper_full_name", "receiver_full_name",
        "current_location", "status", "created_at",
    )
    list_filter = ("status", "shipper_country", "receiver_country")
    search_fields = (
        "tracking_number", "shipper_full_name", "receiver_full_name",
        "dispatch_location", "current_location", "destination_location",
    )
    inlines = (ShipmentPhotoInline,)
    fieldsets = (
        ("Tracking", {"fields": ("tracking_number", "status", "created_at")}),
        ("Route map — dispatch point", {"fields": (
            "dispatch_location", ("dispatch_latitude", "dispatch_longitude"),
            "departure_datetime",
        )}),
        ("Route map — current location", {"fields": (
            "current_location", ("current_latitude", "current_longitude"),
            "current_location_datetime", "transit_point",
        )}),
        ("Route map — destination", {"fields": (
            "destination_location", ("destination_latitude", "destination_longitude"),
            "expected_arrival_datetime",
        )}),
        ("Package details", {"fields": (
            "package_description", "weight", ("price", "amount_due"),
        )}),
        ("Shipper information", {"classes": ("collapse",), "fields": (
            "shipper_full_name", "shipper_city", "shipper_country",
            "shipper_address", "shipper_email",
        )}),
        ("Receiver information", {"classes": ("collapse",), "fields": (
            "receiver_full_name", "receiver_city", "receiver_country",
            "receiver_address", "receiver_email",
        )}),
    )
    readonly_fields = ("created_at",)


@admin.register(ShipmentPhoto)
class ShipmentPhotoAdmin(admin.ModelAdmin):
    list_display = ("shipment", "caption", "uploaded_at")
    search_fields = ("shipment__tracking_number", "caption")

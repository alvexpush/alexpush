from django.core.validators import MaxValueValidator, MinValueValidator
from django.core.validators import FileExtensionValidator
from django.db import models


LATITUDE_VALIDATORS = [MinValueValidator(-90), MaxValueValidator(90)]
LONGITUDE_VALIDATORS = [MinValueValidator(-180), MaxValueValidator(180)]


class Shipment(models.Model):
    STATUS_CHOICES = [
        ("On Hold", "On Hold"),
        ("In Transit", "In Transit"),
        ("Delivered", "Delivered"),
        ("Cancelled", "Cancelled"),
    ]

    tracking_number = models.CharField(max_length=100, unique=True)
    shipper_full_name = models.CharField(max_length=200, blank=True, null=True)
    shipper_city = models.CharField(max_length=200, blank=True, null=True)
    shipper_address = models.TextField(blank=True, null=True)
    shipper_email = models.EmailField(blank=True, null=True)
    shipper_country = models.CharField(max_length=200, blank=True, null=True)
    receiver_full_name = models.CharField(max_length=200, blank=True, null=True)
    receiver_city = models.CharField(max_length=200, blank=True, null=True)
    receiver_address = models.TextField(blank=True, null=True)
    receiver_email = models.EmailField(blank=True, null=True)
    receiver_country = models.CharField(max_length=200, blank=True, null=True)
    package_description = models.TextField(blank=True, null=True)
    transit_point = models.CharField(max_length=200, blank=True, null=True)
    departure_datetime = models.DateTimeField(blank=True, null=True)
    expected_arrival_datetime = models.DateTimeField(blank=True, null=True)
    current_location_datetime = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name="Current location update time",
    )
    price = models.DecimalField(
        "Total value of item",
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
    )
    weight = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    amount_due = models.DecimalField(
        "Amount due",
        max_digits=10,
        decimal_places=2,
        default=0,
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="On Hold")

    dispatch_location = models.CharField(
        max_length=200,
        blank=True,
        help_text="Name shown for the dispatch point, e.g. Lagos Distribution Hub.",
    )
    dispatch_latitude = models.DecimalField(
        max_digits=9, decimal_places=6, blank=True, null=True,
        validators=LATITUDE_VALIDATORS,
    )
    dispatch_longitude = models.DecimalField(
        max_digits=9, decimal_places=6, blank=True, null=True,
        validators=LONGITUDE_VALIDATORS,
    )
    current_location = models.CharField(
        max_length=200,
        blank=True,
        help_text="The package's latest known location.",
    )
    current_latitude = models.DecimalField(
        max_digits=9, decimal_places=6, blank=True, null=True,
        validators=LATITUDE_VALIDATORS,
    )
    current_longitude = models.DecimalField(
        max_digits=9, decimal_places=6, blank=True, null=True,
        validators=LONGITUDE_VALIDATORS,
    )
    destination_location = models.CharField(
        max_length=200,
        blank=True,
        help_text="Name shown for the final destination.",
    )
    destination_latitude = models.DecimalField(
        max_digits=9, decimal_places=6, blank=True, null=True,
        validators=LATITUDE_VALIDATORS,
    )
    destination_longitude = models.DecimalField(
        max_digits=9, decimal_places=6, blank=True, null=True,
        validators=LONGITUDE_VALIDATORS,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.tracking_number


class ShipmentPhoto(models.Model):
    shipment = models.ForeignKey(
        Shipment,
        on_delete=models.CASCADE,
        related_name="photos",
    )
    image = models.FileField(
        upload_to="shipment_photos/%Y/%m/",
        validators=[FileExtensionValidator(["jpg", "jpeg", "png", "webp"])],
        help_text="Accepted formats: JPG, PNG or WebP.",
    )
    caption = models.CharField(max_length=160, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("uploaded_at", "id")

    def __str__(self):
        return self.caption or f"Photo for {self.shipment.tracking_number}"

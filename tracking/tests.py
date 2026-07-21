from django.contrib import admin
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Shipment


@override_settings(
    STORAGES={
        "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
        "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
    }
)
class TrackingResultTests(TestCase):
    def setUp(self):
        self.shipment = Shipment.objects.create(
            tracking_number="POVA-PREMIUM-01",
            status="In Transit",
            shipper_full_name="Ada Sender",
            shipper_address="12 Marina Road",
            receiver_full_name="Bola Receiver",
            receiver_address="7 Central Avenue",
            dispatch_location="Lagos Dispatch Hub",
            dispatch_latitude=6.524379,
            dispatch_longitude=3.379206,
            current_location="Benin Transit Point",
            current_latitude=6.335000,
            current_longitude=5.603700,
            destination_location="Abuja Delivery Centre",
            destination_latitude=9.076479,
            destination_longitude=7.398574,
            price="12500.50",
            amount_due="3500.25",
        )

    def test_tracking_result_contains_route_and_modern_sections(self):
        response = self.client.get(
            reverse("tracking_result"),
            {"tracking_number": "pova-premium-01"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Movement timeline")
        self.assertContains(response, "Ada Sender")
        self.assertContains(response, "Bola Receiver")
        self.assertContains(response, "Benin Transit Point")
        self.assertContains(response, "Total value of item")
        self.assertContains(response, "$12500.50")
        self.assertContains(response, "Amount due")
        self.assertContains(response, "$3500.25")
        self.assertContains(response, '"type": "current"')
        self.assertEqual(len(response.context["route_points"]), 3)

        html = response.content.decode()
        self.assertLess(html.index("Shipper &amp; receiver"), html.index("Movement timeline"))
        self.assertLess(html.index("Movement timeline"), html.index("Live route"))

    def test_unknown_tracking_number_has_friendly_empty_state(self):
        response = self.client.get(
            reverse("tracking_result"),
            {"tracking_number": "UNKNOWN"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No match found")

    def test_partial_coordinates_are_not_sent_to_map(self):
        self.shipment.current_longitude = None
        self.shipment.save(update_fields=["current_longitude"])

        response = self.client.get(
            reverse("tracking_result"),
            {"tracking_number": self.shipment.tracking_number},
        )

        self.assertEqual(len(response.context["route_points"]), 2)

    def test_financial_values_are_editable_in_admin(self):
        shipment_admin = admin.site._registry[Shipment]

        self.assertNotIn("price", shipment_admin.readonly_fields)
        self.assertNotIn("amount_due", shipment_admin.readonly_fields)
        self.assertEqual(Shipment._meta.get_field("price").verbose_name, "Total value of item")
        self.assertEqual(Shipment._meta.get_field("amount_due").verbose_name, "Amount due")

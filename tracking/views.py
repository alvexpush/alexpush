from django.shortcuts import render

from .models import Shipment


def home(request):
    return render(request, "index.html")


def about(request):
    return render(request, "about.html")


def contact(request):
    return render(request, "contact.html")


def service(request):
    return render(request, "service.html")


def tracking_form(request):
    return render(request, "tracking.html")


def track_shipment(request):
    tracking_number = request.GET.get("tracking_number", "").strip()
    shipment = None
    if tracking_number:
        shipment = (
            Shipment.objects.prefetch_related("photos")
            .filter(tracking_number__iexact=tracking_number)
            .first()
        )

    route_points = []
    if shipment:
        candidates = (
            ("dispatch", shipment.dispatch_location or shipment.shipper_city or "Dispatch point", shipment.dispatch_latitude, shipment.dispatch_longitude),
            ("current", shipment.current_location or shipment.transit_point or "Current location", shipment.current_latitude, shipment.current_longitude),
            ("destination", shipment.destination_location or shipment.receiver_city or "Destination", shipment.destination_latitude, shipment.destination_longitude),
        )
        route_points = [
            {"type": point_type, "label": label, "lat": float(lat), "lng": float(lng)}
            for point_type, label, lat, lng in candidates
            if lat is not None and lng is not None
        ]

    return render(request, "tracking_result.html", {
        "shipment": shipment,
        "tracking_number": tracking_number,
        "route_points": route_points,
    })

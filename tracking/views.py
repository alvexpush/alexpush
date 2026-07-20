from django.shortcuts import render
from .models import Shipment
from django.shortcuts import render, get_object_or_404
from .models import Shipment

def home(request):
    return render(request, "index.html")


def about(request):
    return render(request, "about.html")

def contact(request):
    return render(request, "contact.html")

def service(request):
    return render(request, "service.html")


# 👉 Page that shows the tracking form
def tracking_form(request):
    return render(request, "tracking.html")


# 👉 Page that shows the tracking result

# ...existing code...
def track_shipment(request):
    tracking_number = request.GET.get("tracking_number")  # from <input name="tracking_number">
    shipment = None
    if tracking_number:
        try:
            shipment = Shipment.objects.get(tracking_number=tracking_number)
        except Shipment.DoesNotExist:
            shipment = None
    return render(request, "tracking_result.html", {"shipment": shipment})
# ...existing code...# ...existing code...
def track_shipment(request):
    tracking_number = request.GET.get("tracking_number")
    shipment = None
    if tracking_number:
        try:
            shipment = Shipment.objects.get(tracking_number__iexact=tracking_number)
        except Shipment.DoesNotExist:
            shipment = None
    return render(request, "tracking_result.html", {"shipment": shipment})

def tracking_result(request):
    tracking_number = request.GET.get("tracking_number")
    shipment = Shipment.objects.filter(tracking_number__iexact=tracking_number).first()

    if not shipment:
        return render(request, "tracking_result.html", {
            "shipment": None,
            "step_names": [],
            "current_step": 0,
        })

    # Map the machine values to step numbers
    status_to_step = {
        "ORDER_PLACED": 1,
        "LEFT_WAREHOUSE": 2,
        "IN_TRANSIT": 3,
        "DELIVERED": 4,
    }

    current_step = status_to_step.get(shipment.status, 1)

    return render(request, "tracking_result.html", {
        "shipment": shipment,
        "step_names": ["Order Placed", "Left Warehouse", "In Transit", "Delivered"],
        "current_step": current_step,
    })



def tracking_result(request):
    tracking_number = request.GET.get('tracking_number')
    shipment = get_object_or_404(Shipment, tracking_number__iexact=tracking_number)

    # define the steps
    step_names = ["Order Received", "Left Warehouse", "In Transit", "Delivered"]

    # map your status to step number
    status_to_step = {
        "order_received": 1,
        "left_warehouse": 2,
        "in_transit": 3,
        "delivered": 4,
    }
    current_step = status_to_step.get(shipment.status, 1)

    return render(
        request,
        "trackingresult.html",
        {
            "shipment": shipment,
            "step_names": step_names,
            "current_step": current_step,
        },
    )


# ...existing code...
# ...existing code...

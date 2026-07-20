from django.db import models

class Shipment(models.Model):
    STATUS_CHOICES = [
        ('On Hold', 'On Hold'),
        ('In Transit', 'In Transit'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
        
        
      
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
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    weight = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    amount_due = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ORDER_PLACED')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.tracking_number
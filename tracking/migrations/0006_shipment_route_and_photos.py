import django.core.validators
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("tracking", "0005_alter_shipment_status")]

    operations = [
        migrations.AlterField(
            model_name="shipment", name="status",
            field=models.CharField(choices=[("On Hold", "On Hold"), ("In Transit", "In Transit"), ("Delivered", "Delivered"), ("Cancelled", "Cancelled")], default="On Hold", max_length=20),
        ),
        migrations.AddField(model_name="shipment", name="current_location_datetime", field=models.DateTimeField(blank=True, null=True, verbose_name="Current location update time")),
        migrations.AddField(model_name="shipment", name="dispatch_location", field=models.CharField(blank=True, help_text="Name shown for the dispatch point, e.g. Lagos Distribution Hub.", max_length=200)),
        migrations.AddField(model_name="shipment", name="dispatch_latitude", field=models.DecimalField(blank=True, decimal_places=6, max_digits=9, null=True, validators=[django.core.validators.MinValueValidator(-90), django.core.validators.MaxValueValidator(90)])),
        migrations.AddField(model_name="shipment", name="dispatch_longitude", field=models.DecimalField(blank=True, decimal_places=6, max_digits=9, null=True, validators=[django.core.validators.MinValueValidator(-180), django.core.validators.MaxValueValidator(180)])),
        migrations.AddField(model_name="shipment", name="current_location", field=models.CharField(blank=True, help_text="The package's latest known location.", max_length=200)),
        migrations.AddField(model_name="shipment", name="current_latitude", field=models.DecimalField(blank=True, decimal_places=6, max_digits=9, null=True, validators=[django.core.validators.MinValueValidator(-90), django.core.validators.MaxValueValidator(90)])),
        migrations.AddField(model_name="shipment", name="current_longitude", field=models.DecimalField(blank=True, decimal_places=6, max_digits=9, null=True, validators=[django.core.validators.MinValueValidator(-180), django.core.validators.MaxValueValidator(180)])),
        migrations.AddField(model_name="shipment", name="destination_location", field=models.CharField(blank=True, help_text="Name shown for the final destination.", max_length=200)),
        migrations.AddField(model_name="shipment", name="destination_latitude", field=models.DecimalField(blank=True, decimal_places=6, max_digits=9, null=True, validators=[django.core.validators.MinValueValidator(-90), django.core.validators.MaxValueValidator(90)])),
        migrations.AddField(model_name="shipment", name="destination_longitude", field=models.DecimalField(blank=True, decimal_places=6, max_digits=9, null=True, validators=[django.core.validators.MinValueValidator(-180), django.core.validators.MaxValueValidator(180)])),
        migrations.CreateModel(
            name="ShipmentPhoto",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("image", models.FileField(help_text="Accepted formats: JPG, PNG or WebP.", upload_to="shipment_photos/%Y/%m/", validators=[django.core.validators.FileExtensionValidator(["jpg", "jpeg", "png", "webp"])])),
                ("caption", models.CharField(blank=True, max_length=160)),
                ("uploaded_at", models.DateTimeField(auto_now_add=True)),
                ("shipment", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="photos", to="tracking.shipment")),
            ],
            options={"ordering": ("uploaded_at", "id")},
        ),
    ]

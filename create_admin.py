import os
import django
from django.contrib.auth import get_user_model

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'courier.settings')
django.setup()

User = get_user_model()
username = os.environ.get("ADMIN_USERNAME")
password = os.environ.get("ADMIN_PASSWORD")
email = os.environ.get("ADMIN_EMAIL", "")

if not username or not password:
    raise SystemExit("Set ADMIN_USERNAME and ADMIN_PASSWORD before running this script.")

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
    print("Admin user created successfully.")
else:
    print("Admin user already exists; no changes made.")

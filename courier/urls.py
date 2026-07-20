from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from django.shortcuts import render
from tracking import views


def health_check(request):
    return JsonResponse({'status': 'ok'})


urlpatterns = [
    path('health/', health_check, name='health-check'),
    path('admin/', admin.site.urls),  # ✅ Django Admin
    path('', include('tracking.urls')),  # ✅ Include app URLs first
    path('', lambda request: render(request, 'index.html'), name='homepage'),  # ✅ Homepage last
    path('about/', views.about, name='about'),  # ✅ About page
]

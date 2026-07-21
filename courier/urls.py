from django.contrib import admin
from django.urls import path, include, re_path
from django.http import JsonResponse
from django.shortcuts import render
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve as serve_media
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

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
else:
    # Shipment photos are intentionally public to recipients with a tracking number.
    urlpatterns += [
        re_path(r"^media/(?P<path>.*)$", serve_media, {"document_root": settings.MEDIA_ROOT})
    ]

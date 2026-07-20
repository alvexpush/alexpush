from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('service/', views.service, name='service'),
     path('tracking/', views.tracking_form, name='tracking'),  # form page
    path('tracking/result/', views.track_shipment, name='tracking_result'),  # result page    path('tracking/result/', views.track_shipment, name='tracking_result')    path('tracking/result/', views.track_shipment, name='tracking_result')# result page
]


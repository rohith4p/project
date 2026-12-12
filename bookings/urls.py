
from django.urls import path, include
from . import views

urlpatterns = [

    path('add/', views.add_booking),

    path('resident/<int:resident_id>/', views.resident_bookings),

    path('owner/<int:owner_id>/', views.owner_booking_requests),

    path('approve/<int:bid>/', views.approve_booking),

    path('reject/<int:bid>/', views.reject_booking),

    path('cancel/<int:bid>/', views.cancel_booking),

    path('complete/<int:bid>/', views.complete_booking),

]
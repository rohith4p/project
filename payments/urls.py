
from django.urls import path
from . import views

urlpatterns = [
    # Create payment
    path('create/', views.create_payment, name='create_payment'),

    # Resident payment history
    path(
        'resident/<int:resident_id>/',
        views.resident_payments,
        name='resident_payments'
    ),

    # Owner payment records
    path(
        'owner/<int:owner_id>/',
        views.owner_payments,
        name='owner_payments'
    ),

    # Update payment status
    path(
        'update-status/<int:pid>/',
        views.update_payment_status,
        name='update_payment_status'
    ),
]
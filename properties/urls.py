from django.urls import path
from . import views

urlpatterns = [

    path('add/', views.add_property),
    path('my/<int:owner_id>/', views.my_properties),
    path('detail/<int:pid>/', views.property_detail),
    path('update/<int:pid>/', views.update_property),
    path('delete/<int:pid>/', views.delete_property),

    # Image APIs
    path('images/add/<int:pid>/', views.upload_property_image),
    path('images/<int:pid>/', views.property_images),

    # Status and availability
    path('status/<int:pid>/', views.property_status),
    path('availability/<int:pid>/', views.property_availability),

    # Owner dashboard
    path('owner/dashboard/<int:owner_id>/', views.owner_dashboard),

    # Public property APIs
    path('approved/', views.approved_properties),

    # Admin APIs (temporary unprotected for local testing)
    path('pending/', views.pending_properties),
    path('approve/<int:pid>/', views.approve_property),
    path('reject/<int:pid>/', views.reject_property),
    path('search/', views.search_properties),
]
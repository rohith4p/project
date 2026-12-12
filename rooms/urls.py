
from django.urls import path
from . import views

urlpatterns = [

    # Room APIs
    path('add/', views.add_room),
    path('property/<int:pid>/', views.property_rooms),
    path('detail/<int:rid>/', views.room_detail),
    path('update/<int:rid>/', views.update_room),
    path('delete/<int:rid>/', views.delete_room),

    # Bed APIs
    path('beds/add/', views.add_bed),
    path('beds/<int:rid>/', views.room_beds),
    path('beds/update/<int:bid>/', views.update_bed),

    # Owner dashboard
    path(
        'owner/dashboard/<int:owner_id>/',
        views.owner_room_dashboard
    ),
]

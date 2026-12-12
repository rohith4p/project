
from django.urls import path
from . import views

urlpatterns = [

    path('add/', views.add_resident),

    path('detail/<int:rid>/', views.resident_detail),

    path('owner/<int:owner_id>/', views.owner_residents),

    path('update/<int:rid>/', views.update_resident),

    path('checkin/<int:rid>/', views.check_in),

    path('checkout/<int:rid>/', views.check_out),

]

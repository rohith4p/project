
from django.urls import path
from . import views

urlpatterns = [

    path('add/', views.add_complaint, name='add_complaint'),

    path(
        'resident/<int:resident_id>/',
        views.resident_complaints,
        name='resident_complaints'
    ),

    path(
        'owner/<int:owner_id>/',
        views.owner_complaints,
        name='owner_complaints'
    ),

    path(
        'update/<int:cid>/',
        views.update_complaint_status,
        name='update_complaint_status'
    ),

    path(
        'detail/<int:cid>/',
        views.complaint_detail,
        name='complaint_detail'
    ),

]

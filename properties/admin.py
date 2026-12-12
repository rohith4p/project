from django.contrib import admin
# Register your models here.
from .models import Property, PropertyImage


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'property_name',
        'owner',
        'property_type',
        'monthly_rent',
        'approval_status',
        'is_available'
    )

    list_filter = (
        'property_type',
        'approval_status',
        'is_available'
    )

    search_fields = (
        'property_name',
        'city',
        'owner__username'
    )


@admin.register(PropertyImage)
class PropertyImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'property', 'uploaded_at')
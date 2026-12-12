from django.db import models
from django.conf import settings


class Property(models.Model):

    PROPERTY_TYPES = (
        ('hostel', 'Hostel'),
        ('pg', 'Paying Guest'),
    )

    APPROVAL_STATUS = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='properties'
    )

    property_name = models.CharField(max_length=150)
    property_type = models.CharField(
        max_length=20,
        choices=PROPERTY_TYPES
    )

    description = models.TextField()
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)

    monthly_rent = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    facilities = models.JSONField(default=list, blank=True)

    approval_status = models.CharField(
        max_length=20,
        choices=APPROVAL_STATUS,
        default='pending'
    )

    is_available = models.BooleanField(default=True)

    rejection_reason = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.property_name


class PropertyImage(models.Model):

    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='property_images/'
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.property.property_name
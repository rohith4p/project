from django.db import models

# Create your models here.
from django.conf import settings
from rooms.models import Bed


class Booking(models.Model):

    BOOKING_STATUS = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    )

    resident = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    bed = models.ForeignKey(
        Bed,
        on_delete=models.PROTECT,
        related_name='bookings'
    )

    booking_date = models.DateTimeField(
        auto_now_add=True
    )

    start_date = models.DateField()

    end_date = models.DateField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=BOOKING_STATUS,
        default='pending'
    )

    message = models.TextField(
        blank=True
    )

    rejection_reason = models.TextField(
        blank=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.resident.username} - {self.bed} - {self.status}"

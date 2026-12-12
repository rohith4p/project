from django.db import models

# Create your models here.

from django.conf import settings
from bookings.models import Booking


class Resident(models.Model):

    RESIDENT_STATUS = (
        ('active', 'Active'),
        ('checked_out', 'Checked Out'),
    )

    booking = models.OneToOneField(
        Booking,
        on_delete=models.PROTECT,
        related_name='resident_record'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='resident_records'
    )

    contact = models.CharField(max_length=15)

    address = models.TextField()

    check_in_date = models.DateField(null=True, blank=True)

    check_out_date = models.DateField(null=True, blank=True)

    status = models.CharField(
        max_length=20,
        choices=RESIDENT_STATUS,
        default='active'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username

from django.db import models

# Create your models here.
from properties.models import Property


class Room(models.Model):

    ROOM_TYPES = (
        ('single', 'Single'),
        ('double', 'Double Sharing'),
        ('triple', 'Triple Sharing'),
        ('dormitory', 'Dormitory'),
    )

    room_name = models.CharField(max_length=100)

    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name='rooms'
    )

    room_type = models.CharField(
        max_length=20,
        choices=ROOM_TYPES
    )

    floor_number = models.IntegerField(default=0)

    capacity = models.PositiveIntegerField()

    monthly_rent = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    facilities = models.JSONField(
        default=list,
        blank=True
    )

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.room_name} - {self.property.property_name}"


class Bed(models.Model):

    BED_STATUS = (
        ('available', 'Available'),
        ('occupied', 'Occupied'),
        ('maintenance', 'Under Maintenance'),
    )

    room = models.ForeignKey(
        Room,
        on_delete=models.CASCADE,
        related_name='beds'
    )

    bed_number = models.CharField(max_length=20)

    status = models.CharField(
        max_length=20,
        choices=BED_STATUS,
        default='available'
    )

    def __str__(self):
        return f"{self.room.room_name} - {self.bed_number}"

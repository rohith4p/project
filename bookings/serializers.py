
from rest_framework import serializers
from .models import Booking


class BookingSerializer(serializers.ModelSerializer):

    resident_name = serializers.CharField(
        source='resident.username',
        read_only=True
    )

    bed_number = serializers.CharField(
        source='bed.bed_number',
        read_only=True
    )

    room_name = serializers.CharField(
        source='bed.room.room_name',
        read_only=True
    )

    property_name = serializers.CharField(
        source='bed.room.property.property_name',
        read_only=True
    )

    class Meta:
        model = Booking
        fields = [
            'id',
            'resident',
            'resident_name',
            'bed',
            'bed_number',
            'room_name',
            'property_name',
            'booking_date',
            'start_date',
            'end_date',
            'status',
            'message',
            'rejection_reason',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'resident',
            'booking_date',
            'status',
            'rejection_reason',
            'updated_at'
        ]

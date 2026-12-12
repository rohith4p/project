
from rest_framework import serializers
from .models import Resident


class ResidentSerializer(serializers.ModelSerializer):

    resident_name = serializers.CharField(
        source='user.username',
        read_only=True
    )

    booking_status = serializers.CharField(
        source='booking.status',
        read_only=True
    )

    bed_number = serializers.CharField(
        source='booking.bed.bed_number',
        read_only=True
    )

    room_name = serializers.CharField(
        source='booking.bed.room.room_name',
        read_only=True
    )

    property_name = serializers.CharField(
        source='booking.bed.room.property.property_name',
        read_only=True
    )

    class Meta:
        model = Resident

        fields = [
            'id',
            'booking',
            'booking_status',
            'user',
            'resident_name',
            'bed_number',
            'room_name',
            'property_name',
            'contact',
            'address',
            'check_in_date',
            'check_out_date',
            'status',
            'created_at'
        ]

        read_only_fields = [
            'id',
            'booking',
            'user',
            'status',
            'created_at'
        ]

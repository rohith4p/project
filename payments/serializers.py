
from rest_framework import serializers
from .models import Payment

class PaymentSerializer(serializers.ModelSerializer):

    resident_name = serializers.CharField(
        source='booking.resident.username',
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
        model = Payment

        fields = [
            'id',
            'booking',
            'resident_name',
            'booking_status',
            'bed_number',
            'room_name',
            'property_name',
            'amount',
            'payment_month',
            'payment_method',
            'transaction_id',
            'payment_status',
            'payment_date',
            'created_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'resident_name',
            'booking_status',
            'bed_number',
            'room_name',
            'property_name',
            'payment_status',
            'payment_date',
            'created_at',
            'updated_at'
        ]
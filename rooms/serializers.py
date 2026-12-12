
from rest_framework import serializers
from .models import Room, Bed


class BedSerializer(serializers.ModelSerializer):

    class Meta:
        model = Bed
        fields = [
            'id',
            'room',
            'bed_number',
            'status'
        ]

        read_only_fields = ['id']


class RoomSerializer(serializers.ModelSerializer):

    beds = BedSerializer(many=True, read_only=True)

    class Meta:
        model = Room
        fields = [
            'id',
            'property',
            'room_name',
            'room_type',
            'floor_number',
            'capacity',
            'monthly_rent',
            'facilities',
            'is_available',
            'beds',
            'created_at'
        ]

        read_only_fields = ['id', 'created_at']

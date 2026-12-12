
from rest_framework import serializers
from .models import Complaint


class ComplaintSerializer(serializers.ModelSerializer):

    resident_name = serializers.CharField(
        source='resident.username',
        read_only=True
    )

    property_name = serializers.CharField(
        source='property.property_name',
        read_only=True
    )

    room_name = serializers.CharField(
        source='room.room_name',
        read_only=True,
        allow_null=True
    )

    class Meta:
        model = Complaint

        fields = [
            'id',
            'resident',
            'resident_name',
            'property',
            'property_name',
            'room',
            'room_name',
            'category',
            'subject',
            'description',
            'status',
            'resolution_description',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'resident',
            'status',
            'resolution_description',
            'created_at',
            'updated_at',
        ]

from rest_framework import serializers
from .models import Property, PropertyImage


class PropertyImageSerializer(serializers.ModelSerializer):

    class Meta:
        model = PropertyImage
        fields = ['id', 'image', 'uploaded_at']


class PropertySerializer(serializers.ModelSerializer):

    images = PropertyImageSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = Property
        fields = [
            'id',
            'owner',
            'property_name',
            'property_type',
            'description',
            'address',
            'city',
            'state',
            'pincode',
            'monthly_rent',
            'facilities',
            'approval_status',
            'is_available',
            'rejection_reason',
            'images',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'owner',
            'approval_status',
            'rejection_reason',
            'created_at',
            'updated_at',
        ]

class SearchPropertyImageSerializer(serializers.ModelSerializer):

    class Meta:
        model = PropertyImage
        fields = ['id', 'image']


class SearchPropertySerializer(serializers.ModelSerializer):

    images = SearchPropertyImageSerializer(
        many=True,
        read_only=True
    )

    available_beds = serializers.IntegerField(
        read_only=True
    )

    class Meta:
        model = Property
        fields = [
            'id',
            'property_name',
            'property_type',
            'description',
            'address',
            'city',
            'state',
            'pincode',
            'monthly_rent',
            'facilities',
            'available_beds',
            'images'
        ]
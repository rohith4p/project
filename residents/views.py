from django.shortcuts import render

# Create your views here.

from django.utils import timezone

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Resident
from .serializers import ResidentSerializer
from bookings.models import Booking


@api_view(['POST'])
def add_resident(request):

    booking_id = request.data.get('booking')

    try:
        booking = Booking.objects.get(id=booking_id)
    except Booking.DoesNotExist:
        return Response(
            {'error': 'Booking not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    if booking.status != 'approved':
        return Response(
            {'error': 'Only approved bookings can create resident records'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if Resident.objects.filter(booking=booking).exists():
        return Response(
            {'error': 'Resident record already exists'},
            status=status.HTTP_400_BAD_REQUEST
        )

    serializer = ResidentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save(
            booking=booking,
            user=booking.resident
        )

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['GET'])
def resident_detail(request, rid):

    try:
        resident = Resident.objects.select_related(
            'user', 'booking__bed__room__property'
        ).get(id=rid)
    except Resident.DoesNotExist:
        return Response(
            {'error': 'Resident not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = ResidentSerializer(resident)

    return Response(serializer.data)



@api_view(['GET'])
def owner_residents(request, owner_id):

    residents = Resident.objects.filter(
        booking__bed__room__property__owner_id=owner_id
    ).select_related(
        'user', 'booking__bed__room__property'
    )

    serializer = ResidentSerializer(residents, many=True)

    return Response(serializer.data)



@api_view(['PATCH'])
def update_resident(request, rid):

    try:
        resident = Resident.objects.get(id=rid)
    except Resident.DoesNotExist:
        return Response(
            {'error': 'Resident not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = ResidentSerializer(
        resident,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()

        return Response(serializer.data)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )



@api_view(['PATCH'])
def check_in(request, rid):

    try:
        resident = Resident.objects.get(id=rid)
    except Resident.DoesNotExist:
        return Response(
            {'error': 'Resident not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    if resident.status != 'active':
        return Response(
            {'error': 'Resident is not active'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if resident.check_in_date:
        return Response(
            {'error': 'Resident has already checked in'},
            status=status.HTTP_400_BAD_REQUEST
        )

    resident.check_in_date = timezone.localdate()
    resident.save(update_fields=['check_in_date'])

    return Response({
        'message': 'Resident checked in successfully',
        'check_in_date': resident.check_in_date
    })



@api_view(['PATCH'])
def check_out(request, rid):

    try:
        resident = Resident.objects.get(id=rid)
    except Resident.DoesNotExist:
        return Response(
            {'error': 'Resident not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    if resident.status != 'active':
        return Response(
            {'error': 'Resident has already checked out'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if not resident.check_in_date:
        return Response(
            {'error': 'Resident must check in before checking out'},
            status=status.HTTP_400_BAD_REQUEST
        )

    resident.check_out_date = timezone.localdate()
    resident.status = 'checked_out'
    resident.save()

    return Response({
        'message': 'Resident checked out successfully',
        'check_out_date': resident.check_out_date
    })

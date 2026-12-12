from django.shortcuts import render

# Create your views here.

from django.db import transaction
from django.utils import timezone

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Booking
from .serializers import BookingSerializer
from rooms.models import Bed

@api_view(['POST'])
def add_booking(request):

    resident_id = request.data.get('resident')
    bed_id = request.data.get('bed')

    if not resident_id or not bed_id or not request.data.get('start_date'):
        return Response(
            {'error': 'Resident, bed and start date are required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        bed = Bed.objects.select_related(
            'room__property'
        ).get(id=bed_id)
    except Bed.DoesNotExist:
        return Response(
            {'error': 'Bed not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    if bed.status != 'available':
        return Response(
            {'error': 'This bed is not available'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if bed.room.property.approval_status != 'approved':
        return Response(
            {'error': 'Property is not approved'},
            status=status.HTTP_400_BAD_REQUEST
        )

    serializer = BookingSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save(resident_id=resident_id)
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def resident_bookings(request, resident_id):

    bookings = Booking.objects.filter(
        resident_id=resident_id
    ).select_related(
        'resident', 'bed__room__property'
    )

    serializer = BookingSerializer(bookings, many=True)

    return Response(serializer.data)

@api_view(['GET'])
def owner_booking_requests(request, owner_id):

    bookings = Booking.objects.filter(
        bed__room__property__owner_id=owner_id
    ).select_related(
        'resident', 'bed__room__property'
    )

    serializer = BookingSerializer(bookings, many=True)

    return Response(serializer.data)


@api_view(['PATCH'])
def approve_booking(request, bid):

    with transaction.atomic():

        try:
            booking = Booking.objects.select_for_update().select_related(
                'bed__room__property'
            ).get(id=bid)
        except Booking.DoesNotExist:
            return Response(
                {'error': 'Booking not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        if booking.status != 'pending':
            return Response(
                {'error': 'Only pending bookings can be approved'},
                status=status.HTTP_400_BAD_REQUEST
            )

        bed = Bed.objects.select_for_update().get(id=booking.bed_id)

        if bed.status != 'available':
            return Response(
                {'error': 'Bed is no longer available'},
                status=status.HTTP_400_BAD_REQUEST
            )

        bed.status = 'occupied'
        bed.save(update_fields=['status'])

        booking.status = 'approved'
        booking.save(update_fields=['status', 'updated_at'])

    return Response(
        {'message': 'Booking approved successfully'}
    )


@api_view(['PATCH'])
def reject_booking(request, bid):

    try:
        booking = Booking.objects.get(id=bid)
    except Booking.DoesNotExist:
        return Response(
            {'error': 'Booking not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    if booking.status != 'pending':
        return Response(
            {'error': 'Only pending bookings can be rejected'},
            status=status.HTTP_400_BAD_REQUEST
        )

    reason = request.data.get('rejection_reason', '')

    booking.status = 'rejected'
    booking.rejection_reason = reason
    booking.save()

    return Response(
        {'message': 'Booking rejected successfully'}
    )


@api_view(['PATCH'])
def cancel_booking(request, bid):

    try:
        booking = Booking.objects.get(id=bid)
    except Booking.DoesNotExist:
        return Response(
            {'error': 'Booking not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    if booking.status not in ['pending', 'approved']:
        return Response(
            {'error': 'This booking cannot be cancelled'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if booking.status == 'approved':
        bed = booking.bed
        bed.status = 'available'
        bed.save(update_fields=['status'])

    booking.status = 'cancelled'
    booking.save()

    return Response(
        {'message': 'Booking cancelled successfully'}
    )


@api_view(['PATCH'])
def complete_booking(request, bid):

    try:
        booking = Booking.objects.get(id=bid)
    except Booking.DoesNotExist:
        return Response(
            {'error': 'Booking not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    if booking.status != 'approved':
        return Response(
            {'error': 'Only approved bookings can be completed'},
            status=status.HTTP_400_BAD_REQUEST
        )

    booking.status = 'completed'
    booking.save()

    bed = booking.bed
    bed.status = 'available'
    bed.save(update_fields=['status'])

    return Response(
        {'message': 'Booking completed successfully'}
    )
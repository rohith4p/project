from django.shortcuts import render

# Create your views here.
from django.shortcuts import get_object_or_404
from django.utils import timezone

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from bookings.models import Booking
from .models import Payment
from .serializers import PaymentSerializer

# Payment
@api_view(['POST'])
def create_payment(request):

    booking_id = request.data.get('booking')
    payment_method = request.data.get('payment_method')
    payment_month = request.data.get('payment_month')
    transaction_id = request.data.get('transaction_id', '')

    if not booking_id or not payment_method or not payment_month:
        return Response(
            {'error': 'Booking, payment method and payment month are required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    booking = get_object_or_404(Booking, id=booking_id)

    if booking.status != 'approved':
        return Response(
            {'error': 'Payment can only be created for approved bookings'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if payment_method not in dict(Payment.PAYMENT_METHODS):
        return Response(
            {'error': 'Invalid payment method'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if Payment.objects.filter(
        booking=booking,
        payment_month=payment_month
    ).exists():
        return Response(
            {'error': 'Payment already exists for this month'},
            status=status.HTTP_400_BAD_REQUEST
        )

    
    amount = booking.bed.room.monthly_rent

    payment = Payment.objects.create(
        booking=booking,
        amount=amount,
        payment_month=payment_month,
        payment_method=payment_method,
        transaction_id=transaction_id,
        payment_status='pending'
    )

    serializer = PaymentSerializer(payment)

    return Response(
        {
            'message': 'Payment record created successfully',
            'payment': serializer.data
        },
        status=status.HTTP_201_CREATED
    )

# Resident Payment History
@api_view(['GET'])
def resident_payments(request, resident_id):

    payments = Payment.objects.filter(
        booking__resident_id=resident_id
    ).select_related(
        'booking',
        'booking__resident',
        'booking__bed',
        'booking__bed__room',
        'booking__bed__room__property'
    ).order_by('-created_at')

    serializer = PaymentSerializer(payments, many=True)

    return Response({
        'count': payments.count(),
        'payments': serializer.data
    })

#Owner Payment
@api_view(['GET'])
def owner_payments(request, owner_id):

    payments = Payment.objects.filter(
        booking__bed__room__property__owner_id=owner_id
    ).select_related(
        'booking',
        'booking__resident',
        'booking__bed',
        'booking__bed__room',
        'booking__bed__room__property'
    ).order_by('-created_at')

    serializer = PaymentSerializer(payments, many=True)

    return Response({
        'count': payments.count(),
        'payments': serializer.data
    })

#Update Payment Status
@api_view(['PATCH'])
def update_payment_status(request, pid):

    payment = get_object_or_404(Payment, id=pid)

    new_status = request.data.get('payment_status')

    if new_status not in ['paid', 'failed']:
        return Response(
            {'error': 'Status must be paid or failed'},
            status=status.HTTP_400_BAD_REQUEST
        )

    payment.payment_status = new_status

    if new_status == 'paid':
        payment.payment_date = timezone.now()
    else:
        payment.payment_date = None

    payment.save()

    serializer = PaymentSerializer(payment)

    return Response({
        'message': 'Payment status updated successfully',
        'payment': serializer.data
    })
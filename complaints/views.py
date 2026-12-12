from django.shortcuts import render

# Create your views here.

from django.shortcuts import get_object_or_404

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Complaint
from .serializers import ComplaintSerializer



@api_view(['POST'])
def add_complaint(request):

    serializer = ComplaintSerializer(data=request.data)

    if serializer.is_valid():
        complaint = serializer.save()

        return Response({
            'message': 'Complaint submitted successfully',
            'complaint': ComplaintSerializer(complaint).data
        }, status=status.HTTP_201_CREATED)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['GET'])
def resident_complaints(request, resident_id):

    complaints = Complaint.objects.filter(
        resident_id=resident_id
    ).order_by('-created_at')

    serializer = ComplaintSerializer(complaints, many=True)

    return Response({
        'count': complaints.count(),
        'complaints': serializer.data
    })



@api_view(['GET'])
def owner_complaints(request, owner_id):

    complaints = Complaint.objects.filter(
        property__owner_id=owner_id
    ).order_by('-created_at')

    serializer = ComplaintSerializer(complaints, many=True)

    return Response({
        'count': complaints.count(),
        'complaints': serializer.data
    })


@api_view(['PATCH'])
def update_complaint_status(request, cid):

    complaint = get_object_or_404(Complaint, id=cid)

    new_status = request.data.get('status')

    allowed_statuses = [
        'pending',
        'in_progress',
        'resolved',
        'rejected'
    ]

    if new_status not in allowed_statuses:
        return Response({
            'error': 'Invalid complaint status'
        }, status=status.HTTP_400_BAD_REQUEST)

    complaint.status = new_status

    if 'resolution_description' in request.data:
        complaint.resolution_description = request.data.get(
            'resolution_description'
        )

    complaint.save()

    serializer = ComplaintSerializer(complaint)

    return Response({
        'message': 'Complaint status updated successfully',
        'complaint': serializer.data
    })



@api_view(['GET'])
def complaint_detail(request, cid):

    complaint = get_object_or_404(
        Complaint,
        id=cid
    )

    serializer = ComplaintSerializer(complaint)

    return Response(serializer.data)

from django.db.models import Count, Q
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404

from .models import Property, PropertyImage
from .serializers import PropertySerializer, PropertyImageSerializer,SearchPropertySerializer

User = get_user_model()


@api_view(['POST'])
def add_property(request):

    owner_id = request.data.get('owner_id')

    if not owner_id:
        return Response(
            {'error': 'owner_id is required for temporary testing'},
            status=status.HTTP_400_BAD_REQUEST
        )

    owner = get_object_or_404(User, id=owner_id)

    serializer = PropertySerializer(data=request.data)

    if serializer.is_valid():
        property_obj = serializer.save(
            owner=owner,
            approval_status='pending'
        )

        return Response({
            'message': 'Property submitted for approval',
            'data': PropertySerializer(property_obj).data
        }, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['GET'])
def my_properties(request, owner_id):

    properties = Property.objects.filter(
        owner_id=owner_id
    ).order_by('-created_at')

    serializer = PropertySerializer(properties, many=True)

    return Response(serializer.data)


@api_view(['GET'])
def property_detail(request, pid):

    property_obj = get_object_or_404(Property, id=pid)

    serializer = PropertySerializer(property_obj)

    return Response(serializer.data)

 
@api_view(['PATCH'])
def update_property(request, pid):

    property_obj = get_object_or_404(Property, id=pid)

    if property_obj.approval_status == 'approved':
        property_obj.approval_status = 'pending'
        property_obj.rejection_reason = ''

    serializer = PropertySerializer(
        property_obj,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()

        return Response({
            'message': 'Property updated successfully',
            'data': serializer.data
        })

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


 
@api_view(['DELETE'])
def delete_property(request, pid):

    property_obj = get_object_or_404(Property, id=pid)
    property_obj.delete()

    return Response(
        {'message': 'Property deleted successfully'},
        status=status.HTTP_200_OK
    )


 
@api_view(['POST'])
def upload_property_image(request, pid):

    property_obj = get_object_or_404(Property, id=pid)

    serializer = PropertyImageSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save(property=property_obj)

        return Response({
            'message': 'Image uploaded successfully',
            'data': serializer.data
        }, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

 
@api_view(['GET'])
def property_images(request, pid):

    property_obj = get_object_or_404(Property, id=pid)

    images = property_obj.images.all()

    serializer = PropertyImageSerializer(images, many=True)

    return Response(serializer.data)

 
@api_view(['GET'])
def property_status(request, pid):

    property_obj = get_object_or_404(Property, id=pid)

    return Response({
        'property_id': property_obj.id,
        'property_name': property_obj.property_name,
        'approval_status': property_obj.approval_status,
        'rejection_reason': property_obj.rejection_reason
    })


 
@api_view(['PATCH'])
def property_availability(request, pid):

    property_obj = get_object_or_404(Property, id=pid)

    is_available = request.data.get('is_available')

    if is_available not in [True, False]:
        return Response(
            {'error': 'is_available must be true or false'},
            status=status.HTTP_400_BAD_REQUEST
        )

    property_obj.is_available = is_available
    property_obj.save(update_fields=['is_available', 'updated_at'])

    return Response({
        'message': 'Availability updated successfully',
        'property_name': property_obj.property_name,
        'is_available': property_obj.is_available
    })

 
@api_view(['GET'])
def owner_dashboard(request, owner_id):

    properties = Property.objects.filter(owner_id=owner_id)

    return Response({
        'total_properties': properties.count(),
        'approved': properties.filter(approval_status='approved').count(),
        'pending': properties.filter(approval_status='pending').count(),
        'rejected': properties.filter(approval_status='rejected').count(),
        'available_properties': properties.filter(is_available=True).count(),
        'unavailable_properties': properties.filter(is_available=False).count()
    })

 
@api_view(['GET'])
def approved_properties(request):

    properties = Property.objects.filter(
        approval_status='approved',
        is_available=True
    ).order_by('-created_at')

    serializer = PropertySerializer(properties, many=True)

    return Response(serializer.data)

 
@api_view(['GET'])
def pending_properties(request):

    properties = Property.objects.filter(
        approval_status='pending'
    )

    serializer = PropertySerializer(properties, many=True)

    return Response(serializer.data)

 
@api_view(['PATCH'])
def approve_property(request, pid):

    property_obj = get_object_or_404(Property, id=pid)

    property_obj.approval_status = 'approved'
    property_obj.rejection_reason = ''

    property_obj.save()

    return Response({
        'message': 'Property approved successfully'
    })

 
@api_view(['PATCH'])
def reject_property(request, pid):

    property_obj = get_object_or_404(Property, id=pid)

    reason = request.data.get('rejection_reason', '').strip()

    if not reason:
        return Response(
            {'error': 'Rejection reason is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    property_obj.approval_status = 'rejected'
    property_obj.rejection_reason = reason

    property_obj.save()

    return Response({
        'message': 'Property rejected',
        'reason': reason
    })

 

@api_view(['GET'])
def search_properties(request):

    properties = Property.objects.filter(
        approval_status='approved',
        is_available=True
    ).annotate(
        available_beds=Count(
            'rooms__beds',
            filter=Q(rooms__beds__status='available')
        )
    ).filter(
        available_beds__gt=0
    ).distinct()
    city = request.query_params.get('city')

    if city:
        properties = properties.filter(
            city__icontains=city
        )

    property_type = request.query_params.get('property_type')

    if property_type:
        properties = properties.filter(
            property_type=property_type.lower()
        )

    
    min_rent = request.query_params.get('min_rent')

    if min_rent:
        properties = properties.filter(
            monthly_rent__gte=min_rent
        )


    max_rent = request.query_params.get('max_rent')

    if max_rent:
        properties = properties.filter(
            monthly_rent__lte=max_rent
        )

    
    facilities = request.query_params.get('facilities')

    if facilities:
        facility_list = [
            item.strip()
            for item in facilities.split(',')
            if item.strip()
        ]

        for facility in facility_list:
            properties = properties.filter(
                facilities__contains=[facility]
            )

    serializer = SearchPropertySerializer(
        properties,
        many=True
    )

    return Response({
        'count': properties.count(),
        'results': serializer.data
    })

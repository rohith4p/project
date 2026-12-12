from django.shortcuts import render

# Create your views here.

from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from properties.models import Property
from .models import Room, Bed
from .serializers import RoomSerializer, BedSerializer



def update_room_availability(room):
    room.is_available = room.beds.filter(
        status='available'
    ).exists()
    room.save(update_fields=['is_available'])



@api_view(['POST'])
def add_room(request):

    data = request.data.copy()

    owner_id = data.pop('owner_id', None)

    if not owner_id:
        return Response(
            {'error': 'owner_id is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    property_id = data.get('property')

    property_obj = get_object_or_404(
        Property,
        id=property_id,
        owner_id=owner_id
    )

    if property_obj.approval_status != 'approved':
        return Response(
            {'error': 'Only approved properties can have rooms'},
            status=status.HTTP_400_BAD_REQUEST
        )

    serializer = RoomSerializer(data=data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )



@api_view(['GET'])
def property_rooms(request, pid):

    owner_id = request.query_params.get('owner_id')

    property_obj = get_object_or_404(
        Property,
        id=pid,
        owner_id=owner_id
    )

    rooms = Room.objects.filter(property=property_obj)

    serializer = RoomSerializer(rooms, many=True)

    return Response(serializer.data)



@api_view(['GET'])
def room_detail(request, rid):

    owner_id = request.query_params.get('owner_id')

    room = get_object_or_404(
        Room,
        id=rid,
        property__owner_id=owner_id
    )

    serializer = RoomSerializer(room)

    return Response(serializer.data)



@api_view(['PATCH'])
def update_room(request, rid):

    owner_id = request.query_params.get('owner_id')

    room = get_object_or_404(
        Room,
        id=rid,
        property__owner_id=owner_id
    )

    data = request.data.copy()

    
    data.pop('property', None)

    serializer = RoomSerializer(
        room,
        data=data,
        partial=True
    )

    if serializer.is_valid():

        if 'capacity' in serializer.validated_data:
            new_capacity = serializer.validated_data['capacity']

            if new_capacity < room.beds.count():
                return Response(
                    {'error': 'Capacity cannot be less than existing beds'},
                    status=status.HTTP_400_BAD_REQUEST
                )

        serializer.save()

        return Response(serializer.data)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )



@api_view(['DELETE'])
def delete_room(request, rid):

    owner_id = request.query_params.get('owner_id')

    room = get_object_or_404(
        Room,
        id=rid,
        property__owner_id=owner_id
    )

    room.delete()

    return Response(
        {'message': 'Room deleted successfully'},
        status=status.HTTP_200_OK
    )



@api_view(['POST'])
def add_bed(request):

    data = request.data.copy()

    owner_id = data.pop('owner_id', None)

    if not owner_id:
        return Response(
            {'error': 'owner_id is required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    room_id = data.get('room')

    room = get_object_or_404(
        Room,
        id=room_id,
        property__owner_id=owner_id,
        property__approval_status='approved'
    )

    if room.beds.count() >= room.capacity:
        return Response(
            {'error': 'Room capacity is already full'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if room.beds.filter(
        bed_number=data.get('bed_number')
    ).exists():
        return Response(
            {'error': 'This bed number already exists in the room'},
            status=status.HTTP_400_BAD_REQUEST
        )

    serializer = BedSerializer(data=data)

    if serializer.is_valid():
        serializer.save()
        update_room_availability(room)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['GET'])
def room_beds(request, rid):

    owner_id = request.query_params.get('owner_id')

    room = get_object_or_404(
        Room,
        id=rid,
        property__owner_id=owner_id
    )

    beds = Bed.objects.filter(room=room)

    serializer = BedSerializer(beds, many=True)

    return Response(serializer.data)



@api_view(['PATCH'])
def update_bed(request, bid):

    owner_id = request.query_params.get('owner_id')

    bed = get_object_or_404(
        Bed,
        id=bid,
        room__property__owner_id=owner_id
    )

    data = request.data.copy()

    
    data.pop('room', None)

    serializer = BedSerializer(
        bed,
        data=data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()

        update_room_availability(bed.room)

        return Response(serializer.data)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )



@api_view(['GET'])
def owner_room_dashboard(request, owner_id):

    rooms = Room.objects.filter(
        property__owner_id=owner_id
    )

    total_rooms = rooms.count()

    total_beds = Bed.objects.filter(
        room__property__owner_id=owner_id
    ).count()

    available_beds = Bed.objects.filter(
        room__property__owner_id=owner_id,
        status='available'
    ).count()

    occupied_beds = Bed.objects.filter(
        room__property__owner_id=owner_id,
        status='occupied'
    ).count()

    maintenance_beds = Bed.objects.filter(
        room__property__owner_id=owner_id,
        status='maintenance'
    ).count()

    return Response({
        'total_rooms': total_rooms,
        'total_beds': total_beds,
        'available_beds': available_beds,
        'occupied_beds': occupied_beds,
        'maintenance_beds': maintenance_beds
    })

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Booking, Membership
from .serializers import MembershipSerializer
from rest_framework import status
from .serializers import BookingSerializer
from rest_framework.views import APIView

@api_view(['GET'])
def membership_list(request):
    memberships = Membership.objects.all()
    serializer = MembershipSerializer(
        memberships,
        many=True,
        context={'request': request}
    )
    return Response(serializer.data)

class BookingView(APIView):
    def get(self, request):
        bookings = Booking.objects.all()  # Можно фильтровать по пользователю, если нужно
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = BookingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['DELETE'])
def delete_booking(request, booking_id):
    try:
        booking = Booking.objects.get(id=booking_id)
        booking.delete()  # полностью удаляем из базы
        return Response({'message': 'Booking deleted'}, status=status.HTTP_200_OK)
    except Booking.DoesNotExist:
        return Response({'error': 'Booking not found'}, status=status.HTTP_404_NOT_FOUND)

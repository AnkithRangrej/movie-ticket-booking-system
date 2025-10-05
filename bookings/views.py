from django.shortcuts import render
from rest_framework import generics, permissions, status
from .serializers import UserSignupSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Movie, Show, Booking
from .serializers import MovieSerializer, ShowSerializer, BookingSerializer
from django.shortcuts import get_object_or_404
from .serializers import BookSeatInputSerializer
from drf_yasg.utils import swagger_auto_schema

# Create your views here.

class SignupView(generics.CreateAPIView):
    serializer_class = UserSignupSerializer

# List all movies
class MovieListView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

# List all shows for a movie
class MovieShowListView(generics.ListAPIView):
    serializer_class = ShowSerializer

    def get_queryset(self):
        movie_id = self.kwargs['pk']
        return Show.objects.filter(movie__id=movie_id)

# Book a seat for a show
class BookSeatView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    @swagger_auto_schema(
        request_body=BookSeatInputSerializer  # This exposes 'seat_number' in Swagger
    )
    def post(self, request, pk):
        show = get_object_or_404(Show, pk=pk)
        seat_number = request.data.get('seat_number')
        if not seat_number:
            return Response({"error": "seat_number is required."}, status=400)
        # Check for double booking or overbooking
        if Booking.objects.filter(show=show, seat_number=seat_number, status='booked').exists():
            return Response({"error": "Seat already booked"}, status=400)
        if Booking.objects.filter(show=show, status='booked').count() >= show.total_seats:
            return Response({"error": "All seats are booked"}, status=400)
        booking = Booking.objects.create(
            user=request.user, show=show, seat_number=seat_number, status='booked'
        )
        return Response(BookingSerializer(booking).data, status=status.HTTP_201_CREATED)

# Cancel a booking
class CancelBookingView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        booking = get_object_or_404(Booking, pk=pk, user=request.user)
        if booking.status == 'cancelled':
            return Response({"error": "Booking already cancelled"}, status=400)
        booking.status = 'cancelled'
        booking.save()
        return Response({"success": "Booking cancelled"}, status=200)

# List bookings for current user
class MyBookingsView(generics.ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)

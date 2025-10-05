from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Movie, Show, Booking

class UserSignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user
    

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ['id', 'title', 'duration']

class ShowSerializer(serializers.ModelSerializer):
    movie = MovieSerializer(read_only=True)
    class Meta:
        model = Show
        fields = ['id', 'movie', 'screen_name', 'datetime', 'total_seats']

class BookingSerializer(serializers.ModelSerializer):
    show = ShowSerializer(read_only=True)
    class Meta:
        model = Booking
        fields = ['id', 'show', 'seat_number', 'status', 'created_at']

class BookSeatInputSerializer(serializers.Serializer):
    seat_number = serializers.IntegerField()

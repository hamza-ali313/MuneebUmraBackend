from rest_framework import serializers
from .models import Tour, Itinerary, Hotel, Transport

class ItinerarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Itinerary
        fields = ['id', 'day_number', 'title', 'description', 'activities']

class TourSerializer(serializers.ModelSerializer):
    itineraries = ItinerarySerializer(many=True, read_only=True)
    
    class Meta:
        model = Tour
        fields = [
            'id', 'title', 'slug', 'duration', 'price', 'short_description',
            'description', 'image', 'gallery_images', 'included', 'excluded',
            'is_active', 'itineraries', 'created_at'
        ]

class HotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'

class TransportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transport
        fields = '__all__'
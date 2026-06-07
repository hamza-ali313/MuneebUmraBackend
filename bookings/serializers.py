from rest_framework import serializers
from .models import Booking, SavedPackage
from tours.serializers import TourSerializer, HotelSerializer, TransportSerializer

class BookingSerializer(serializers.ModelSerializer):
    tour_details = TourSerializer(source='tour', read_only=True)
    hotel_details = HotelSerializer(source='selected_hotel', read_only=True)
    transport_details = TransportSerializer(source='selected_transport', read_only=True)
    
    class Meta:
        model = Booking
        fields = [
            'id', 'user', 'tour', 'tour_details', 'selected_hotel', 'hotel_details',
            'selected_transport', 'transport_details', 'number_of_adults',
            'number_of_children', 'number_of_infants', 'travel_date',
            'base_price', 'total_price', 'status', 'special_requests', 'booking_date'
        ]
        read_only_fields = ['user', 'booking_date']

class SavedPackageSerializer(serializers.ModelSerializer):
    tour_details = TourSerializer(source='tour', read_only=True)
    hotel_details = HotelSerializer(source='selected_hotel', read_only=True)
    transport_details = TransportSerializer(source='selected_transport', read_only=True)
    
    class Meta:
        model = SavedPackage
        fields = '__all__'
        read_only_fields = ['user', 'created_at']
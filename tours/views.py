from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.shortcuts import get_object_or_404
from .models import Tour, Hotel, Transport
from .serializers import TourSerializer, HotelSerializer, TransportSerializer

class TourViewSet(viewsets.ModelViewSet):
    """ViewSet for Tour operations"""
    queryset = Tour.objects.filter(is_active=True)
    serializer_class = TourSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured tours (first 4)"""
        featured_tours = self.queryset[:4]
        serializer = self.get_serializer(featured_tours, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def related(self, request, pk=None):
        """Get related tours"""
        tour = self.get_object()
        related = self.queryset.exclude(id=tour.id)[:3]
        serializer = self.get_serializer(related, many=True)
        return Response(serializer.data)

class HotelViewSet(viewsets.ModelViewSet):
    queryset = Hotel.objects.filter(is_active=True)
    serializer_class = HotelSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    @action(detail=False, methods=['get'])
    def by_city(self, request):
        city = request.query_params.get('city')
        if city:
            hotels = self.queryset.filter(city=city)
            serializer = self.get_serializer(hotels, many=True)
            return Response(serializer.data)
        return Response([])

class TransportViewSet(viewsets.ModelViewSet):
    queryset = Transport.objects.filter(is_active=True)
    serializer_class = TransportSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
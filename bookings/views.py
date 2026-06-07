from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Booking, SavedPackage
from .serializers import BookingSerializer, SavedPackageSerializer

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()   # add this
    
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Users can only see their own bookings"""
        return Booking.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class SavedPackageViewSet(viewsets.ModelViewSet):
    queryset = SavedPackage.objects.all()   # add this
    serializer_class = SavedPackageSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return SavedPackage.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
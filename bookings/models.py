from django.db import models
from django.contrib.auth import get_user_model
from tours.models import Tour, Hotel, Transport

User = get_user_model()

class Booking(models.Model):
    """Main booking model for customized packages"""
    BOOKING_STATUS = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    tour = models.ForeignKey(Tour, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Custom selections
    selected_hotel = models.ForeignKey(Hotel, on_delete=models.SET_NULL, null=True, blank=True)
    selected_transport = models.ForeignKey(Transport, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Travelers info
    number_of_adults = models.IntegerField(default=1)
    number_of_children = models.IntegerField(default=0)
    number_of_infants = models.IntegerField(default=0)
    
    # Dates
    travel_date = models.DateField()
    booking_date = models.DateTimeField(auto_now_add=True)
    
    # Pricing
    base_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Status
    status = models.CharField(max_length=20, choices=BOOKING_STATUS, default='pending')
    
    # Additional info
    special_requests = models.TextField(blank=True)
    payment_id = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return f"Booking #{self.id} - {self.user.username}"

class SavedPackage(models.Model):
    """For users to save their customized packages without booking"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='saved_packages')
    name = models.CharField(max_length=200)
    tour = models.ForeignKey(Tour, on_delete=models.SET_NULL, null=True)
    selected_hotel = models.ForeignKey(Hotel, on_delete=models.SET_NULL, null=True)
    selected_transport = models.ForeignKey(Transport, on_delete=models.SET_NULL, null=True)
    number_of_adults = models.IntegerField(default=1)
    number_of_children = models.IntegerField(default=0)
    travel_date = models.DateField(null=True, blank=True)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.name}"
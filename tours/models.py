from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Tour(models.Model):
    """Main Tour/Package model"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    duration = models.CharField(max_length=50, help_text="e.g., 7 Days / 6 Nights")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    short_description = models.TextField(max_length=300)
    description = models.TextField()
    image = models.ImageField(upload_to='tours/')
    gallery_images = models.JSONField(default=list, blank=True, help_text="List of image URLs")
    
    # Additional details
    included = models.JSONField(default=list, help_text="List of included items")
    excluded = models.JSONField(default=list, help_text="List of excluded items")
    
    # Availability
    is_active = models.BooleanField(default=True)
    available_from = models.DateField(null=True, blank=True)
    available_until = models.DateField(null=True, blank=True)
    
    # SEO
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(max_length=500, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title

class Itinerary(models.Model):
    """Day by day itinerary for tours"""
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name='itineraries')
    day_number = models.IntegerField()
    title = models.CharField(max_length=200)
    description = models.TextField()
    activities = models.JSONField(default=list, blank=True)
    
    class Meta:
        ordering = ['day_number']
    
    def __str__(self):
        return f"{self.tour.title} - Day {self.day_number}"

class Hotel(models.Model):
    """Hotel options for packages"""
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100, choices=[('makkah', 'Makkah'), ('madinah', 'Madinah')])
    star_rating = models.IntegerField(choices=[(3, '3 Star'), (4, '4 Star'), (5, '5 Star')])
    distance_to_haram = models.IntegerField(help_text="Distance in meters")
    price_per_person = models.DecimalField(max_digits=10, decimal_places=2)
    amenities = models.JSONField(default=list)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.name} ({self.star_rating}★)"

class Transport(models.Model):
    """Transportation options"""
    TRANSPORT_TYPES = [
        ('bus', 'Bus'),
        ('van', 'Van'),
        ('car', 'Private Car'),
        ('luxury', 'Luxury Vehicle'),
    ]
    
    name = models.CharField(max_length=100)
    transport_type = models.CharField(max_length=20, choices=TRANSPORT_TYPES)
    capacity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name
from django.contrib import admin
from .models import Tour, Itinerary, Hotel, Transport

@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ['title', 'duration', 'price', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Itinerary)
class ItineraryAdmin(admin.ModelAdmin):
    list_display = ['tour', 'day_number', 'title']
    list_filter = ['tour']

@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'star_rating', 'price_per_person']
    list_filter = ['city', 'star_rating', 'is_active']

@admin.register(Transport)
class TransportAdmin(admin.ModelAdmin):
    list_display = ['name', 'transport_type', 'capacity', 'price']
    list_filter = ['transport_type', 'is_active']
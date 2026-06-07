from django.contrib import admin
from .models import Booking, SavedPackage

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'travel_date', 'total_price', 'status']
    list_filter = ['status', 'travel_date']
    search_fields = ['user__username', 'user__email']

@admin.register(SavedPackage)
class SavedPackageAdmin(admin.ModelAdmin):
    list_display = ['user', 'name', 'total_price', 'created_at']
    list_filter = ['created_at']
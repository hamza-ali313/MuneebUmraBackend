import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'umrah_backend.settings')
django.setup()

from tours.models import Tour, Hotel, Transport
from django.contrib.auth import get_user_model

User = get_user_model()

print("Starting to add sample data...")

# Create sample tours
tours_data = [
    {
        'title': 'Economy Umrah Package',
        'slug': 'economy_umrah_package',
        'duration': '7 Days / 6 Nights',
        'price': 899,
        'short_description': 'Affordable Umrah package with quality accommodations',
        'description': 'Complete Umrah experience with comfortable accommodations and transport. Perfect for budget-conscious pilgrims who want quality service.',
        'included': ['3-star hotel in Makkah', '2-star hotel in Madinah', 'Visa assistance', 'Airport transfers'],
        'excluded': ['Flight tickets', 'Meals', 'Personal expenses'],
        'is_active': True,
    },
    {
        'title': 'Premium Umrah Package',
        'slug': 'premium_umrah_package',
        'duration': '10 Days / 9 Nights',
        'price': 1499,
        'short_description': 'Luxury accommodations close to Haram',
        'description': 'Experience Umrah in comfort with 5-star hotels and VIP services. Includes guided religious sessions and premium transportation.',
        'included': ['5-star hotel in Makkah', '4-star hotel in Madinah', 'Visa assistance', 'Private transport', 'Breakfast included'],
        'excluded': ['Flight tickets', 'Lunch & Dinner', 'Personal expenses'],
        'is_active': True,
    },
    {
        'title': 'Deluxe Hajj Package',
        'slug': 'deluxe_hajj_package',
        'duration': '21 Days / 20 Nights',
        'price': 3999,
        'short_description': 'Complete Hajj guidance with expert scholars',
        'description': 'Full-service Hajj package with experienced guides and premium accommodations near the holy sites.',
        'included': ['Premium tent in Mina', '5-star hotels', 'Expert guidance', 'All meals', 'Transport between sites'],
        'excluded': ['Flight tickets', 'Personal expenses', 'Qurbani'],
        'is_active': True,
    },
    {
        'title': 'Family Umrah Package',
        'slug': 'family_umrah_package',
        'duration': '8 Days / 7 Nights',
        'price': 1199,
        'short_description': 'Family-friendly package with group discounts',
        'description': 'Special package designed for families with children. Includes family rooms and child-friendly services.',
        'included': ['Family rooms', 'Child-friendly services', 'Visa assistance', 'Group transport', 'Basic meals'],
        'excluded': ['Flight tickets', 'Personal expenses', 'Extra activities'],
        'is_active': True,
    },
]

# Add tours to database
for tour_data in tours_data:
    tour, created = Tour.objects.get_or_create(title=tour_data['slug'], defaults=tour_data)
    if created:
        print(f"✓ Added tour: {tour.title}")
    else:
        print(f"⚠ Tour already exists: {tour.title}")

# Create sample hotels
hotels_data = [
    {'name': 'Swissotel Makkah', 'city': 'makkah', 'star_rating': 5, 'distance_to_haram': 100, 'price_per_person': 150, 'amenities': ['WiFi', 'Restaurant', 'Room Service', 'Parking'], 'is_active': True},
    {'name': 'Pullman ZamZam Makkah', 'city': 'makkah', 'star_rating': 5, 'distance_to_haram': 200, 'price_per_person': 130, 'amenities': ['WiFi', 'Restaurant', 'Gym', 'Spa'], 'is_active': True},
    {'name': 'Anjum Hotel Makkah', 'city': 'makkah', 'star_rating': 4, 'distance_to_haram': 500, 'price_per_person': 90, 'amenities': ['WiFi', 'Restaurant', 'Parking'], 'is_active': True},
    {'name': 'Hilton Madinah', 'city': 'madinah', 'star_rating': 5, 'distance_to_haram': 150, 'price_per_person': 140, 'amenities': ['WiFi', 'Restaurant', 'Pool', 'Gym'], 'is_active': True},
    {'name': 'Dar Al Taqwa Hotel', 'city': 'madinah', 'star_rating': 4, 'distance_to_haram': 50, 'price_per_person': 120, 'amenities': ['WiFi', 'Restaurant', 'Room Service'], 'is_active': True},
]

# Add hotels to database
for hotel_data in hotels_data:
    hotel, created = Hotel.objects.get_or_create(name=hotel_data['name'], defaults=hotel_data)
    if created:
        print(f"✓ Added hotel: {hotel.name}")
    else:
        print(f"⚠ Hotel already exists: {hotel.name}")

# Create sample transport options
transport_data = [
    {'name': 'Economy Bus', 'transport_type': 'bus', 'capacity': 45, 'price': 200, 'is_active': True},
    {'name': 'Private Van', 'transport_type': 'van', 'capacity': 7, 'price': 500, 'is_active': True},
    {'name': 'Luxury Car', 'transport_type': 'luxury', 'capacity': 4, 'price': 800, 'is_active': True},
    {'name': 'Standard Bus', 'transport_type': 'bus', 'capacity': 50, 'price': 300, 'is_active': True},
]

# Add transport to database
for transport_data in transport_data:
    transport, created = Transport.objects.get_or_create(name=transport_data['name'], defaults=transport_data)
    if created:
        print(f"✓ Added transport: {transport.name}")
    else:
        print(f"⚠ Transport already exists: {transport.name}")

print("\n" + "="*50)
print("Sample data added successfully!")
print("="*50)
print(f"\nTotal Tours: {Tour.objects.count()}")
print(f"Total Hotels: {Hotel.objects.count()}")
print(f"Total Transport Options: {Transport.objects.count()}")
print("\nYou can now view your data at: http://127.0.0.1:8000/admin/")
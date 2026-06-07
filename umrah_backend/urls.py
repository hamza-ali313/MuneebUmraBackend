from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter
from tours.views import TourViewSet, HotelViewSet, TransportViewSet
from bookings.views import BookingViewSet, SavedPackageViewSet
from contact.views import ContactMessageViewSet, NewsletterSubscriberViewSet
from accounts.views import RegisterView, LoginView, ProfileView

# Create router for ViewSets
router = DefaultRouter()
router.register('tours', TourViewSet)
router.register('hotels', HotelViewSet)
router.register('transport', TransportViewSet)
router.register('bookings', BookingViewSet)
router.register('saved-packages', SavedPackageViewSet)
router.register('contact-messages', ContactMessageViewSet)
router.register('newsletter', NewsletterSubscriberViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    
    # Authentication endpoints
    path('api/register/', RegisterView.as_view(), name='register'),
    path('api/login/', LoginView.as_view(), name='login'),
    path('api/profile/', ProfileView.as_view(), name='profile'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
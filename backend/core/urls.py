from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from estates.views import EstateViewSet, ApartmentViewSet
from billing.views import InvoiceViewSet, PaymentViewSet, LeaseViewSet, LeaseDocumentViewSet
from maintenance.views import MaintenanceRequestViewSet
from comms.views import AnnouncementViewSet, MessageViewSet
from bookings.views import AmenityViewSet, BookingViewSet

router = DefaultRouter()
# Estates
router.register(r'estates', EstateViewSet)
router.register(r'apartments', ApartmentViewSet)
# Billing
router.register(r'invoices', InvoiceViewSet)
router.register(r'payments', PaymentViewSet)
router.register(r'leases', LeaseViewSet)
router.register(r'lease-documents', LeaseDocumentViewSet)
# Maintenance
router.register(r'maintenance-requests', MaintenanceRequestViewSet)
# Communications
router.register(r'announcements', AnnouncementViewSet)
router.register(r'messages', MessageViewSet)
# Bookings
router.register(r'amenities', AmenityViewSet)
router.register(r'bookings', BookingViewSet)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/accounts/", include("accounts.urls")),
    path("api/", include(router.urls)),
]
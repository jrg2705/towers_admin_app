from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import IsManager
from .models import Amenity, Booking
from .serializers import AmenitySerializer, BookingSerializer

class AmenityViewSet(viewsets.ModelViewSet):
    """
    ViewSet para las áreas comunes (amenities).
    - Solo managers pueden crear/editar/borrar.
    - Todos los residentes de la torre pueden verlas.
    """
    queryset = Amenity.objects.all()
    serializer_class = AmenitySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.estate:
            return self.queryset.filter(estate=user.estate)
        return self.queryset.none()

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [IsAuthenticated()]
        return [IsAuthenticated(), IsManager()]

class BookingViewSet(viewsets.ModelViewSet):
    """
    ViewSet para las reservas de áreas comunes.
    - Cualquiera puede crear/editar una reserva.
    - Los usuarios ven sus propias reservas, los managers ven todas las de su torre.
    - Solo los managers pueden borrar reservas.
    """
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_manager and user.estate:
            return self.queryset.filter(amenity__estate=user.estate)
        return self.queryset.filter(user=user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_permissions(self):
        # Un usuario puede crear, listar, ver y editar sus reservas.
        # Solo un manager puede borrar la reserva de otro usuario.
        if self.action == 'destroy':
            return [IsAuthenticated(), IsManager()]
        return [IsAuthenticated()]
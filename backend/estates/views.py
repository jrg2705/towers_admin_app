from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import IsManager
from .models import Estate, Apartment
from .serializers import EstateSerializer, ApartmentSerializer

class EstateViewSet(viewsets.ModelViewSet):
    queryset = Estate.objects.all()
    serializer_class = EstateSerializer
    # Solo los managers pueden modificar (crear, editar, borrar)
    # Cualquier usuario autenticado puede ver
    permission_classes = [IsAuthenticated, IsManager]

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            # Permite a cualquier usuario autenticado ver la lista y los detalles
            return [IsAuthenticated()]
        # Para 'create', 'update', 'partial_update', 'destroy' se requiere ser manager
        return [IsAuthenticated(), IsManager()]

class ApartmentViewSet(viewsets.ModelViewSet):
    queryset = Apartment.objects.all()
    serializer_class = ApartmentSerializer
    permission_classes = [IsAuthenticated] # Se asume que la lógica de filtrado se hace abajo

    def get_queryset(self):
        user = self.request.user
        if user.is_manager:
            # El manager ve todos los apartamentos de su torre
            return Apartment.objects.filter(estate=user.estate)
        # Un usuario normal ve solo su apartamento (si está ligado directamente)
        # Esta lógica puede necesitar ajuste según tu modelo de datos
        return Apartment.objects.filter(resident=user) # Asumiendo que tienes un campo 'resident'

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import IsManager
from .models import MaintenanceRequest
from .serializers import MaintenanceRequestSerializer

class MaintenanceRequestViewSet(viewsets.ModelViewSet):
    queryset = MaintenanceRequest.objects.all()
    serializer_class = MaintenanceRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_manager:
            # El manager ve todas las solicitudes de su torre
            if user.estate:
                return MaintenanceRequest.objects.filter(estate=user.estate)
            return MaintenanceRequest.objects.none()
        
        # Un usuario normal ve solo sus solicitudes
        return MaintenanceRequest.objects.filter(resident=user)

    def perform_create(self, serializer):
        # Cualquier usuario autenticado puede crear una solicitud.
        # Se asigna automáticamente a su usuario y su torre.
        serializer.save(resident=self.request.user, estate=self.request.user.estate)

    def get_permissions(self):
        """
        Permisos específicos para cada acción.
        """
        if self.action in ['create', 'list', 'retrieve']:
            # Cualquiera puede crear, listar y ver sus solicitudes
            return [IsAuthenticated()]
        # Para actualizar o borrar, se necesita ser manager
        return [IsAuthenticated(), IsManager()]

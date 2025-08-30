from django.db.models import Q
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import IsManager
from .models import Announcement, Message
from .serializers import AnnouncementSerializer, MessageSerializer

class AnnouncementViewSet(viewsets.ModelViewSet):
    """
    ViewSet para los anuncios de la torre.
    - Solo managers pueden crear/editar/borrar.
    - Todos los residentes de la torre pueden verlos.
    """
    queryset = Announcement.objects.all()
    serializer_class = AnnouncementSerializer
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

class MessageViewSet(viewsets.ModelViewSet):
    """
    ViewSet para la mensajería entre usuarios.
    - Cualquiera puede enviar un mensaje.
    - Solo puedes ver los mensajes que envías o recibes.
    - Los mensajes no se pueden editar ni borrar para mantener la integridad.
    """
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return self.queryset.filter(Q(sender=user) | Q(receiver=user))

    def perform_create(self, serializer):
        serializer.save(sender=self.request.user)
    
    http_method_names = ['get', 'post', 'head', 'options'] # Deshabilita PUT, PATCH, DELETE
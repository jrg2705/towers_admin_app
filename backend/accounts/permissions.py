from rest_framework.permissions import BasePermission

class IsManager(BasePermission):
    """
    Permite acceso solo a administradores de torre.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_manager)

class IsOwnerOrReadOnly(BasePermission):
    """
    Permite que un usuario vea y edite solo su propia información.
    """
    def has_object_permission(self, request, view, obj):
        return obj == request.user

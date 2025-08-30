from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import UserProfile

class UserProfileAdmin(UserAdmin):
    # Agrega los campos personalizados a los fieldsets para que sean editables
    fieldsets = UserAdmin.fieldsets + (
        ('Información Personalizada', {'fields': ('phone', 'estate', 'is_manager')}),
    )
    # Agrega campos al listado de usuarios
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'estate', 'is_manager')
    # Activa el widget de doble panel para los permisos y grupos
    filter_horizontal = ('groups', 'user_permissions')

# Registra el modelo UserProfile con la clase de admin personalizada
admin.site.register(UserProfile, UserProfileAdmin)

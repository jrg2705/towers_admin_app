from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from estates.serializers import ApartmentSerializer

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    # Define the nested serializer field for the owned apartments
    owned_apartments = ApartmentSerializer(many=True, read_only=True)

    class Meta:
        model = User
        # Add the new field to the list of fields to be serialized
        fields = ["id", "username", "email", "phone", "is_manager", "estate", "owned_apartments"]

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        # Añadimos info extra al token
        token['username'] = user.username
        token['estate_id'] = user.estate.id if user.estate else None
        return token
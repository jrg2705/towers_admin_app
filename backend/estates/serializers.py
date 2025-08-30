from rest_framework import serializers
from .models import Estate, Apartment
from billing.serializers import LeaseSerializer

class EstateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estate
        fields = "__all__"


class ApartmentSerializer(serializers.ModelSerializer):
    leases = LeaseSerializer(many=True, read_only=True)

    class Meta:
        model = Apartment
        fields = [
            "id",
            "estate",
            "number",
            "floor",
            "owner",
            "resident",
            "leases",
        ]
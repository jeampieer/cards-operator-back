from rest_framework import serializers
from applications.cards.models.location import Location

class LocationSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = "__all__"

class LocationSerializerResponse(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = "__all__"


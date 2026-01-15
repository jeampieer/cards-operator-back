from rest_framework import serializers
from applications.management.models import Control

class ControlSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = Control
        fields = "__all__"

class ControlSerializerResponse(serializers.ModelSerializer):
    class Meta:
        model = Control
        fields = "__all__"
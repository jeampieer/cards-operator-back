from rest_framework import serializers
from applications.users.models import Guard

class GuardSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = Guard
        fields = "__all__"

class GuardSerializerResponse(serializers.ModelSerializer):
    class Meta:
        model = Guard
        fields = "__all__"
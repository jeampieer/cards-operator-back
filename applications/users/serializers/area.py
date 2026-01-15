from rest_framework import serializers
from applications.users.models import Area

class AreaSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = Area
        fields = "__all__"

class AreaSerializerResponse(serializers.ModelSerializer):
    class Meta:
        model = Area
        fields = "__all__"
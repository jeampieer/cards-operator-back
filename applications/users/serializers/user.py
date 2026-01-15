from rest_framework import serializers
from applications.users.models import User
from applications.users.serializers import AreaSerializerRequest, CompanySerializerRequest
from applications.users.serializers.guard import GuardSerializerRequest

class UserSerializerRequest(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = "__all__"

class UserSerializerResponse(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    area_model = AreaSerializerRequest(source="area")
    guard_model = GuardSerializerRequest(source="guard")
    company_model = CompanySerializerRequest(source="company")
    class Meta:
        model = User
        fields = "__all__"


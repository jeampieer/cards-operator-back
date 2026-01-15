from rest_framework import serializers
from applications.users.models import Company

class CompanySerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = "__all__"

class CompanySerializerResponse(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = "__all__"
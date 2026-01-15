from rest_framework import serializers
from applications.alcohol.models import AlcoholTest
from applications.users.serializers import  UserSerializerRequest, CompanySerializerRequest
from applications.management.serializers import ControlSerializerRequest

class AlcoholTestSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = AlcoholTest
        fields = "__all__"

class AlcoholTestSerializerResponse(serializers.ModelSerializer):
    company_model = CompanySerializerRequest(source="company")
    control_model = ControlSerializerRequest(source="control")
    user_model = UserSerializerRequest(source="user")
    author_model = UserSerializerRequest(source="author")
    class Meta:
        model = AlcoholTest
        fields = "__all__"
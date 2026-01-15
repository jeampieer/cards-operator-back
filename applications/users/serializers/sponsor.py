from rest_framework import serializers
from applications.users.models import Sponsor
from applications.users.serializers import AreaSerializerRequest, UserSerializerRequest

class SponsorSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = Sponsor
        fields = "__all__"

class SponsorSerializerResponse(serializers.ModelSerializer):
    area_model = AreaSerializerRequest(source="area")
    user_model = UserSerializerRequest(source="user")
    class Meta:
        model = Sponsor
        fields = "__all__"
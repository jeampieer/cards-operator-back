from rest_framework import serializers
from applications.cards.models.alert import Alert
from applications.cards.serializers.card import CardSerializerRequest
from applications.users.serializers.user import UserSerializerRequest

class AlertSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = Alert
        fields = "__all__"

class AlertSerializerResponse(serializers.ModelSerializer):
    card_model = CardSerializerRequest(source="card")
    user_model = UserSerializerRequest(source="user")
    class Meta:
        model = Alert
        fields = "__all__"


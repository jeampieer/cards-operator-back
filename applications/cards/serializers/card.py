from rest_framework import serializers
from applications.cards.models import Card

class CardSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = Card
        fields = "__all__"

class CardSerializerResponse(serializers.ModelSerializer):
    class Meta:
        model = Card
        fields = "__all__"


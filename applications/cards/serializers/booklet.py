from rest_framework import serializers
from applications.cards.models import Booklet
from applications.cards.serializers.card import CardSerializerRequest

class BookletSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = Booklet
        fields = "__all__"

class BookletSerializerResponse(serializers.ModelSerializer):
    card_model = CardSerializerRequest(source="card")
    class Meta:
        model = Booklet
        fields = "__all__"


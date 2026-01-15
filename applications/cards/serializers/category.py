from rest_framework import serializers
from applications.cards.models import Category
from applications.cards.serializers.booklet import BookletSerializerRequest

class CategorySerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"

class CategorySerializerResponse(serializers.ModelSerializer):
    booklet_model = BookletSerializerRequest(source="booklet")
    class Meta:
        model = Category
        fields = "__all__"


class CategorySerializerCustom(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('name', 'order')


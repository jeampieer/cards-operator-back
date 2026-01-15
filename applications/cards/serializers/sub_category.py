from rest_framework import serializers
from applications.cards.models import SubCategory
from applications.cards.serializers.category import CategorySerializerRequest

class SubCategorySerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = "__all__"

class SubCategorySerializerResponse(serializers.ModelSerializer):
    category_model = CategorySerializerRequest(source="category")
    class Meta:
        model = SubCategory
        fields = "__all__"


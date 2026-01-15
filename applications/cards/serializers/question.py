from rest_framework import serializers
from applications.cards.models import Question
from applications.cards.serializers.category import CategorySerializerRequest
from applications.cards.serializers.sub_category import SubCategorySerializerRequest

class QuestionSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = "__all__"

class QuestionSerializerResponse(serializers.ModelSerializer):
    category_model = CategorySerializerRequest(source="category")
    sub_category_model = SubCategorySerializerRequest(source="sub_category")
    class Meta:
        model = Question
        fields = "__all__"


class QuestionSerializerDepthResponse(serializers.ModelSerializer):
    category_model = CategorySerializerRequest(source="category")
    sub_category_model = SubCategorySerializerRequest(source="sub_category")
    class Meta:
        model = Question
        fields = "__all__"
    depth = 3
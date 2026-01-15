from rest_framework import serializers
from applications.cards.models import Answer
from applications.cards.serializers.question import QuestionSerializerRequest
from applications.users.serializers.user import UserSerializerRequest

class AnswerSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = "__all__"

class AnswerSerializerResponse(serializers.ModelSerializer):
    question_model = QuestionSerializerRequest(source="question")
    user_model = UserSerializerRequest(source="user")
    class Meta:
        model = Answer
        fields = "__all__"


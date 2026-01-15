from rest_framework import serializers
from applications.cards.models import BookletUserAnswer
from applications.cards.serializers.booklet_user import BookletUserSerializerRequest
from applications.cards.serializers.question import QuestionSerializerRequest

class BookletUserAnswerSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = BookletUserAnswer
        fields = "__all__"

class BookletUserAnswerSerializerResponse(serializers.ModelSerializer):
    booklet_user_model = BookletUserSerializerRequest(source="booklet_user")
    question_model = QuestionSerializerRequest(source="question")
    class Meta:
        model = BookletUserAnswer
        fields = "__all__"


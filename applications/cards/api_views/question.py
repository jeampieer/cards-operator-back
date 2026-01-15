from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.cards.models import Question
from applications.cards.serializers import (
    QuestionSerializerRequest,
    QuestionSerializerResponse,
    QuestionSerializerDepthResponse,
)
from applications.users.groups import IsGroupPermitted


class BaseQuestionView:
    model = Question
    request_serializer = QuestionSerializerRequest
    response_serializer = QuestionSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class QuestionListView(BaseQuestionView, CustomListView):
    pass


class QuestionDetailView(BaseQuestionView, CustomDetailView):
    pass


class QuestionFilterView(BaseQuestionView, CustomFilterView):
    model = Question
    request_serializer = QuestionSerializerResponse
    response_serializer = QuestionSerializerResponse
    serializer_depth_class = QuestionSerializerDepthResponse

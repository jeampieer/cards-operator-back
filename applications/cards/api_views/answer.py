from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.cards.models import Answer
from applications.cards.serializers import (
    AnswerSerializerRequest,
    AnswerSerializerResponse,
)
from applications.users.groups import IsGroupPermitted


class BaseAnswerView:
    model = Answer
    request_serializer = AnswerSerializerRequest
    response_serializer = AnswerSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class AnswerListView(BaseAnswerView, CustomListView):
    pass


class AnswerDetailView(BaseAnswerView, CustomDetailView):
    pass


class AnswerFilterView(BaseAnswerView, CustomFilterView):
    pass

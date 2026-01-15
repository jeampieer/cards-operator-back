from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.alcohol.models import AlcoholTest
from applications.alcohol.serializers import (
    AlcoholTestSerializerRequest,
    AlcoholTestSerializerResponse,
)
from applications.users.groups import IsGroupPermitted


class BaseAlcoholTestView:
    model = AlcoholTest
    request_serializer = AlcoholTestSerializerRequest
    response_serializer = AlcoholTestSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class AlcoholTestListView(BaseAlcoholTestView, CustomListView):
    pass


class AlcoholTestDetailView(BaseAlcoholTestView, CustomDetailView):
    pass


class AlcoholTestFilterView(BaseAlcoholTestView, CustomFilterView):
    pass

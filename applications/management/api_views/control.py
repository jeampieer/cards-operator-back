from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.management.models import Control
from applications.management.serializers import (
    ControlSerializerRequest,
    ControlSerializerResponse,
)
from applications.users.groups import IsGroupPermitted


class BaseControlView:
    model = Control
    request_serializer = ControlSerializerRequest
    response_serializer = ControlSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class ControlListView(BaseControlView, CustomListView):
    pass


class ControlDetailView(BaseControlView, CustomDetailView):
    pass


class ControlFilterView(BaseControlView, CustomFilterView):
    pass

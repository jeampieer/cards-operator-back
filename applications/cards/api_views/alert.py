from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.cards.models.alert import Alert
from applications.cards.serializers.alert import (
    AlertSerializerRequest,
    AlertSerializerResponse,
)
from applications.users.groups import IsGroupPermitted


class BaseAlertView:
    model = Alert
    request_serializer = AlertSerializerRequest
    response_serializer = AlertSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class AlertListView(BaseAlertView, CustomListView):
    pass


class AlertDetailView(BaseAlertView, CustomDetailView):
    pass


class AlertFilterView(BaseAlertView, CustomFilterView):
    pass

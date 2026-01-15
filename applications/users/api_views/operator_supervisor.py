from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.users.models import OperatorSupervisor
from applications.users.serializers.operator_supervisor import (
    OperatorSupervisorSerializerRequest,
    OperatorSupervisorSerializerResponse,
)
from applications.users.groups import IsGroupPermitted


class BaseOperatorSupervisorView:
    model = OperatorSupervisor
    request_serializer = OperatorSupervisorSerializerRequest
    response_serializer = OperatorSupervisorSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class OperatorSupervisorListView(BaseOperatorSupervisorView, CustomListView):
    pass


class OperatorSupervisorDetailView(BaseOperatorSupervisorView, CustomDetailView):
    pass


class OperatorSupervisorFilterView(BaseOperatorSupervisorView, CustomFilterView):
    pass

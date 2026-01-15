from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.users.models import Area
from applications.users.serializers import AreaSerializerRequest, AreaSerializerResponse
from applications.users.groups import IsGroupPermitted


class BaseAreaView:
    model = Area
    request_serializer = AreaSerializerRequest
    response_serializer = AreaSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class AreaListView(BaseAreaView, CustomListView):
    pass


class AreaDetailView(BaseAreaView, CustomDetailView):
    pass


class AreaFilterView(BaseAreaView, CustomFilterView):
    pass

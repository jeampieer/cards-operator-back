from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.users.models import User
from applications.users.serializers.user import (
    UserSerializerRequest,
    UserSerializerResponse,
)
from applications.users.groups import IsGroupPermitted


class BaseUserView:
    model = User
    request_serializer = UserSerializerRequest
    response_serializer = UserSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class UserListView(BaseUserView, CustomListView):
    pass


class UserDetailView(BaseUserView, CustomDetailView):
    pass


class UserFilterView(BaseUserView, CustomFilterView):
    pass

from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.users.models import Company
from applications.users.serializers import (
    CompanySerializerRequest,
    CompanySerializerResponse,
)
from applications.users.groups import IsGroupPermitted


class BaseCompanyView:
    model = Company
    request_serializer = CompanySerializerRequest
    response_serializer = CompanySerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class CompanyListView(BaseCompanyView, CustomListView):
    pass


class CompanyDetailView(BaseCompanyView, CustomDetailView):
    pass


class CompanyFilterView(BaseCompanyView, CustomFilterView):
    pass

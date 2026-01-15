from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.cards.models import SubCategory
from applications.cards.serializers import (
    SubCategorySerializerRequest,
    SubCategorySerializerResponse,
)
from applications.users.groups import IsGroupPermitted


class BaseSubCategoryView:
    model = SubCategory
    request_serializer = SubCategorySerializerRequest
    response_serializer = SubCategorySerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class SubCategoryListView(BaseSubCategoryView, CustomListView):
    pass


class SubCategoryDetailView(BaseSubCategoryView, CustomDetailView):
    pass


class SubCategoryFilterView(BaseSubCategoryView, CustomFilterView):
    pass

from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.cards.models import Category
from applications.cards.serializers import (
    CategorySerializerRequest,
    CategorySerializerResponse,
)
from applications.users.groups import IsGroupPermitted


class BaseCategoryView:
    model = Category
    request_serializer = CategorySerializerRequest
    response_serializer = CategorySerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class CategoryListView(BaseCategoryView, CustomListView):
    pass


class CategoryDetailView(BaseCategoryView, CustomDetailView):
    pass


class CategoryFilterView(BaseCategoryView, CustomFilterView):
    pass

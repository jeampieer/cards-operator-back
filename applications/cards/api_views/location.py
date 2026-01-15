from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.cards.models.location import Location
from applications.cards.serializers.location import (
    LocationSerializerRequest,
    LocationSerializerResponse,
)
from applications.users.groups import IsGroupPermitted


class BaseLocationView:
    model = Location
    request_serializer = LocationSerializerRequest
    response_serializer = LocationSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class LocationListView(BaseLocationView, CustomListView):
    pass


class LocationDetailView(BaseLocationView, CustomDetailView):
    pass


class LocationFilterView(BaseLocationView, CustomFilterView):
    pass

from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.users.models import Sponsor
from applications.users.serializers import (
    SponsorSerializerRequest,
    SponsorSerializerResponse,
)
from applications.users.groups import IsGroupPermitted


class BaseSponsorView:
    model = Sponsor
    request_serializer = SponsorSerializerRequest
    response_serializer = SponsorSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class SponsorListView(BaseSponsorView, CustomListView):
    pass


class SponsorDetailView(BaseSponsorView, CustomDetailView):
    pass


class SponsorFilterView(BaseSponsorView, CustomFilterView):
    pass

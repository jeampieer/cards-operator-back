from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.cards.models import Card
from applications.cards.serializers import CardSerializerRequest, CardSerializerResponse
from applications.users.groups import IsGroupPermitted


class BaseCardView:
    model = Card
    request_serializer = CardSerializerRequest
    response_serializer = CardSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class CardListView(BaseCardView, CustomListView):
    pass


class CardDetailView(BaseCardView, CustomDetailView):
    pass


class CardFilterView(BaseCardView, CustomFilterView):
    pass

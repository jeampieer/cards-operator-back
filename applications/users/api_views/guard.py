from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.users.models import Guard
from applications.users.serializers.guard import (
    GuardSerializerRequest,
    GuardSerializerResponse,
)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from applications.users.groups import IsGroupPermitted


class BaseGuardView:
    model = Guard
    request_serializer = GuardSerializerRequest
    response_serializer = GuardSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class GuardListView(BaseGuardView, CustomListView):
    pass


class GuardDetailView(BaseGuardView, CustomDetailView):
    pass


class GuardFilterView(BaseGuardView, CustomFilterView):
    pass


class GuardPowerBIView(APIView):
    authentication_classes = []  # Remove all authentication classes
    permission_classes = [AllowAny]

    def get(self, request, *args, **kwargs):
        # Filtrar usuarios con role 'SUPERVISOR'
        guards = Guard.objects.filter(state=True)
        serialized_guards = []
        for guard in guards:
            serialized_guard = {
                "id": guard.id,
                "name": guard.name,
            }
            serialized_guards.append(serialized_guard)
        return Response(serialized_guards)

from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.cards.models import Booklet
from applications.cards.serializers import (
    BookletSerializerRequest,
    BookletSerializerResponse,
)
from applications.cards.models.category import Category
from applications.cards.serializers.category import CategorySerializerCustom
from rest_framework import generics
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from applications.users.groups import IsGroupPermitted


class BaseBookletView:
    model = Booklet
    request_serializer = BookletSerializerRequest
    response_serializer = BookletSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class BookletListView(BaseBookletView, CustomListView):
    pass


class BookletDetailView(BaseBookletView, CustomDetailView):
    pass


class BookletFilterView(BaseBookletView, CustomFilterView):
    pass


class BookletCategoryQuestionsAPIView(generics.ListAPIView):
    serializer_class = CategorySerializerCustom

    def get_queryset(self):
        booklet_id = self.kwargs["booklet_id"]
        return Category.objects.filter(booklet_id=booklet_id).order_by("order")

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.serializer_class(queryset, many=True)
        return Response(serializer.data)

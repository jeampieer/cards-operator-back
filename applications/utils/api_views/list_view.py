from rest_framework.pagination import PageNumberPagination
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from applications.utils.resp_tools import Resp
from rest_framework import status
from django.contrib.auth.hashers import make_password

import traceback


class CustomListView(APIView, PageNumberPagination):
    permission_classes = (IsAuthenticated,)

    model = None
    request_serializer = None
    response_serializer = None

    def get_model(self):
        return self.model

    def get_response_serializer(self):
        return self.response_serializer

    def get_request_serializer(self):
        return self.request_serializer

    def get(self, request, format=None):
        try:
            queryset = self.model.objects.select_related().order_by("-created")

            results = self.paginate_queryset(queryset, request, view=self)
            previous_link = self.get_previous_link()
            next_link = self.get_next_link()
            count = queryset.count()

            is_paginated = bool(request.GET.get("page", None))

            if is_paginated:
                data = self.response_serializer(results, many=True).data
            else:
                data = self.request_serializer(queryset, many=True).data
            return Resp(
                data_=data,
                pagination_=is_paginated,
                previous_link_=previous_link,
                next_link_=next_link,
                count_=count,
            ).send()

        except:
            tb = traceback.format_exc()
            print(tb)
            return Resp(
                msg_=tb, status_=False, code_=status.HTTP_500_INTERNAL_SERVER_ERROR
            ).send()

    def post(self, request, format=None):
        try:
            # Verificar si el usuario tiene permiso para agregar un objeto
            add_permission = (
                f"{self.model._meta.app_label}.add_{self.model._meta.model_name}"
            )
            if not request.user.has_perm(add_permission):
                return Resp(
                    msg_="No tienes permiso para crear este objeto.",
                    status_=False,
                    code_=status.HTTP_403_FORBIDDEN,
                ).send()
            # Validar si es una lista o un diccionario
            if isinstance(request.data, list):
                # Si es una creación masiva
                object_serializer = self.request_serializer(
                    data=request.data, many=True
                )
            else:
                # Si es solo un objeto
                object_serializer = self.request_serializer(data=request.data)

            if object_serializer.is_valid():
                object_serializer.save()

                return Resp(
                    data_=object_serializer.data, code_=status.HTTP_201_CREATED
                ).send()

            return Resp(
                data_=object_serializer.errors,
                msg_="Ocurrió un error al crear" + str(self.model.__name__),
                code_=status.HTTP_400_BAD_REQUEST,
                status_=False,
            ).send()

        except Exception:
            print(traceback.format_exc())
            return Resp(
                msg_="Ocurrió un error al crear" + str(self.model.__name__),
                status_=False,
                code_=status.HTTP_500_INTERNAL_SERVER_ERROR,
            ).send()

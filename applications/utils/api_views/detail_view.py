from applications.utils.resp_tools import Resp
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.hashers import make_password


class CustomDetailView(APIView):

    permission_classes = (IsAuthenticated,)

    model = None
    request_serializer = None
    response_serializer = None
    removable = False

    def get_model(self):
        return self.model

    def get_response_serializer(self):
        return self.response_serializer

    def get_request_serializer(self):
        return self.request_serializer

    def get(self, request, pk, format=None):
        try:
            model = self.get_model()
            filter = request.data.get("filter", None)
            if filter:
                obj = model.objects.get(**filter)
            else:
                obj = model.objects.get(pk=pk)
            serializer = self.get_response_serializer()(obj)
            return Resp(data_=serializer.data).send()

        except model.DoesNotExist:
            return Resp(
                msg_=str(self.model.__name__) + " no existente",
                status_=False,
                code_=status.HTTP_400_BAD_REQUEST,
            ).send()

    def put(self, request, pk, format=None):
        try:
            # Verificar permiso de cambio
            change_permission = (
                f"{self.model._meta.app_label}.change_{self.model._meta.model_name}"
            )
            if not request.user.has_perm(change_permission):
                return Resp(
                    msg_="No tienes permiso para actualizar este objeto.",
                    status_=False,
                    code_=status.HTTP_403_FORBIDDEN,
                ).send()

            model = self.get_model()
            filter = request.data.get("filter_put", None)
            if filter:
                obj = model.objects.get(**filter)
            else:
                obj = model.objects.get(pk=pk)
            serializer = self.get_request_serializer()(
                obj, data=request.data, partial=True
            )

            if serializer.is_valid():
                serializer.save()
                return Resp(
                    data_=serializer.data,
                    msg_=str(self.model.__name__) + " actualizado correctamente",
                ).send()

            return Resp(
                data_=serializer.errors,
                msg_="Error al actualizar objeto",
                status_=False,
                code_=status.HTTP_400_BAD_REQUEST,
            ).send()

        except model.DoesNotExist:
            return Resp(
                msg_="Objeto no existente",
                status_=False,
                code_=status.HTTP_400_BAD_REQUEST,
            ).send()

    def delete(self, request, pk, format=None):
        try:
            # Verificar permiso de eliminación
            delete_permission = (
                f"{self.model._meta.app_label}.delete_{self.model._meta.model_name}"
            )
            if not request.user.has_perm(delete_permission):
                return Resp(
                    msg_="No tienes permiso para eliminar este objeto.",
                    status_=False,
                    code_=status.HTTP_403_FORBIDDEN,
                ).send()

            model = self.get_model()
            obj = model.objects.get(pk=pk)

            if self.removable is True:
                obj.delete()
            else:
                obj.state = False
                obj.save()

            return Resp(
                msg_=str(self.model.__name__) + " desactivado correctamente"
            ).send()

        except model.DoesNotExist:
            return Resp(
                msg_=str(self.model.__name__) + " no existente",
                status_=False,
                code_=status.HTTP_400_BAD_REQUEST,
            ).send()

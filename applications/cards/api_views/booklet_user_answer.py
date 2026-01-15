from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView

from applications.cards.models import BookletUserAnswer, BookletUser, Question
from applications.users.models import User
from applications.cards.serializers import (
    BookletUserAnswerSerializerRequest,
    BookletUserAnswerSerializerResponse,
)

from firebase_admin.messaging import Message, Notification
from fcm_django.models import FCMDevice
from applications.utils.resp_tools import Resp
from rest_framework import status
import traceback
from applications.users.groups import IsGroupPermitted


class BookletUserAnswerListView(CustomListView):
    model = BookletUserAnswer
    request_serializer = BookletUserAnswerSerializerRequest
    response_serializer = BookletUserAnswerSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]

    def post(self, request, format=None):
        try:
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
                saved_objects = object_serializer.save()

                try:
                    # Verificar si algún objeto tiene type_answer igual a "RED"
                    if isinstance(request.data, list):
                        for instance in saved_objects:
                            if instance.type_answer == "RED":
                                try:
                                    records = User.object.filter(
                                        role="SUPERVISOR", state=True
                                    )
                                    devicesend = FCMDevice.objects.filter(
                                        user__in=[value.pk for value in records],
                                    )

                                    cartilla_user = BookletUser.objects.get(
                                        pk=instance.booklet_user.id
                                    )
                                    question = Question.objects.get(
                                        pk=instance.question.id
                                    )

                                    devicesend.send_message(
                                        Message(
                                            notification=Notification(
                                                title="Pregunta con respuesta crítica",
                                                body="""Usuario: {0}\Pregunta: {1}\n""".format(
                                                    cartilla_user.user.first_name.upper(),
                                                    question.name,
                                                ),
                                            ),
                                            data={
                                                "id": str(instance.booklet_user.id),
                                                "booklet_user": str(
                                                    instance.booklet_user.id
                                                ),
                                                "type": "danger_answer",
                                                "module": "booklet",
                                            },
                                        )
                                    )
                                    print(
                                        "SUCCESS al enviar notificación por pregunta crítica"
                                    )

                                except:
                                    print(
                                        "ERROR al enviar notificación por pregunta crítica"
                                    )
                                    print(traceback.format_exc())

                    if object_serializer.data["type_answer"] == "RED":
                        try:
                            records = User.object.filter(role="SUPERVISOR", state=True)
                            devicesend = FCMDevice.objects.filter(
                                user__in=[value.pk for value in records],
                            )

                            cartilla_user = BookletUser.objects.get(
                                pk=object_serializer.data["booklet_user"]
                            )
                            question = Question.objects.get(
                                pk=object_serializer.data["question"]
                            )

                            for device in devicesend:
                                device.send_message(
                                    Message(
                                        notification=Notification(
                                            title="Pregunta con respuesta crítica",
                                            body="""Usuario: {0}\Pregunta: {1}\n""".format(
                                                cartilla_user.user.first_name.upper(),
                                                question.name,
                                            ),
                                        ),
                                        data={
                                            "id": str(
                                                object_serializer.data["booklet_user"]
                                            ),
                                            "booklet_user": str(
                                                object_serializer.data["booklet_user"]
                                            ),
                                            "type": "danger_answer",
                                            "module": "booklet",
                                        },
                                    )
                                )
                            print("SUCCESS al enviar notificación por pregunta crítica")

                        except:
                            print("ERROR al enviar notificación por pregunta crítica")
                            print(traceback.format_exc())
                except:
                    print("ERROR ")
                    print(traceback.format_exc())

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


class BookletUserAnswerDetailView(CustomDetailView):
    model = BookletUserAnswer
    request_serializer = BookletUserAnswerSerializerRequest
    response_serializer = BookletUserAnswerSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class BookletUserAnswerFilterView(CustomFilterView):
    model = BookletUserAnswer
    request_serializer = BookletUserAnswerSerializerRequest
    response_serializer = BookletUserAnswerSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]

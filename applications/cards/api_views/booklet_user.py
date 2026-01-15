from applications.utils.api_views.list_view import CustomListView
from applications.utils.api_views.detail_view import CustomDetailView
from applications.utils.api_views.filter_view import CustomFilterView
from applications.cards.models import BookletUser
from applications.users.models import User
from applications.cards.serializers import (
    BookletUserSerializerRequest,
    BookletUserSerializerResponse,
)
from applications.cards.serializers.alert import AlertSerializerRequest
from rest_framework.throttling import UserRateThrottle

from fcm_django.models import FCMDevice
from firebase_admin.messaging import Message, Notification
import traceback
from rest_framework.views import APIView
from applications.utils.resp_tools import Resp
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.db.models import F
from applications.users.groups import IsGroupPermitted


class BaseBookletUserView:
    model = BookletUser
    request_serializer = BookletUserSerializerRequest
    response_serializer = BookletUserSerializerResponse
    permission_classes = [IsGroupPermitted]

    @property
    def required_permissions(self):
        return [f"{self.model._meta.app_label}.view_{self.model._meta.model_name}"]


class BookletUserListView(BaseBookletUserView, CustomListView):
    pass


class BookletUserDetailView(BaseBookletUserView, CustomDetailView):
    pass


class BookletUserFilterView(BaseBookletUserView, CustomFilterView):
    pass


class BookletUserDanger(APIView):
    def post(self, request, *args):

        try:
            records = User.object.filter(role="SUPERVISOR", state=True)
            devicesend = FCMDevice.objects.filter(
                user__in=[value.pk for value in records],
            )

            user = User.objects.get(pk=request.data["user"])
            msg = request.data["message"]

            devicesend.send_message(
                Message(
                    notification=Notification(
                        title="AVISO DE RIESGO CRÍTICO",
                        body="""Usuario: {0}\Mensaje: {1}\n""".format(
                            user.first_name.upper(), msg
                        ),
                    ),
                    data={
                        "id": str(user.pk),
                        "type": "danger_risk",
                        "module": "booklet",
                    },
                )
            )

            alert_data = {
                "card": request.data.get("card"),
                "user": request.data.get("user"),
                "geo_latitud": request.data.get("geo_latitud"),
                "geo_longitud": request.data.get("geo_longitud"),
                "geo_altura": request.data.get("geo_altura"),
                "date_time": request.data.get("date_time"),
            }
            alert_serializer = AlertSerializerRequest(data=alert_data)
            if alert_serializer.is_valid():
                alert_serializer.save()
            else:
                print("ERROR al serializar datos de Alert:", alert_serializer.errors)

            print("Notificacion enviada correctamente")

        except:
            print("ERROR al enviar notificación por riesgo crítico")
            print(traceback.format_exc())

        return Resp(msg_="NOTIFICACIONES ENVIADAS").send()


class SupervisorInfoAPIView(APIView):
    def get(self, request, format=None):
        try:
            supervisors = User.objects.filter(role=User.Role.SUPERVISOR)
            supervisor_info = []

            for supervisor in supervisors:
                booklet_user_count = BookletUser.objects.filter(
                    user_supervisor=supervisor, status=BookletUser.STAND_BY
                ).count()
                supervisor_data = {
                    "supervisor": f"{supervisor.first_name} {supervisor.last_name}",
                    "booklet_user_standby_count": booklet_user_count,
                }
                supervisor_info.append(supervisor_data)

            return Response(supervisor_info)

        except:
            tb = traceback.format_exc()
            print(tb)
            return Resp(
                msg_=tb, status_=False, code_=status.HTTP_400_BAD_REQUEST
            ).send()


class BlooketUserAreaChartView(APIView):

    def post(self, request, format=None, **kwargs):
        try:
            filter = request.data.get("filter", {})
            exclude = request.data.get("exclude", {})

            data = BookletUser.objects.get_booklet_per_area(filter, exclude)

            serializer_data = list(data)

            return Resp(
                data_=serializer_data,
            ).send()

        except:
            tb = traceback.format_exc()
            print(tb)
            return Resp(
                msg_=tb, status_=False, code_=status.HTTP_400_BAD_REQUEST
            ).send()


class BlooketUserDangerChartView(APIView):

    def post(self, request, format=None, **kwargs):
        try:
            filter = request.data.get("filter", {})
            exclude = request.data.get("exclude", {})

            data = BookletUser.objects.get_booklet_per_danger(filter, exclude)

            serializer_data = list(data)

            return Resp(
                data_=serializer_data,
            ).send()

        except:
            tb = traceback.format_exc()
            print(tb)
            return Resp(
                msg_=tb, status_=False, code_=status.HTTP_400_BAD_REQUEST
            ).send()


class BlooketUserAverageChartView(APIView):

    def post(self, request, format=None, **kwargs):
        try:
            filter = request.data.get("filter", {})
            exclude = request.data.get("exclude", {})

            data = BookletUser.objects.get_booklet_average(filter, exclude)

            serializer_data = data

            return Resp(
                data_=serializer_data,
            ).send()

        except:
            tb = traceback.format_exc()
            print(tb)
            return Resp(
                msg_=tb, status_=False, code_=status.HTTP_400_BAD_REQUEST
            ).send()


class BlooketUserAverageWeekChartView(APIView):

    def post(self, request, format=None, **kwargs):
        try:
            filter = request.data.get("filter", {})
            exclude = request.data.get("exclude", {})

            data = BookletUser.objects.get_booklet_average_week(filter, exclude)

            serializer_data = data

            return Resp(
                data_=serializer_data,
            ).send()

        except:
            tb = traceback.format_exc()
            print(tb)
            return Resp(
                msg_=tb, status_=False, code_=status.HTTP_400_BAD_REQUEST
            ).send()


class BlooketUserChartAll(APIView):
    authentication_classes = []  # Remove all authentication classes
    permission_classes = [AllowAny]

    def post(self, request, format=None, **kwargs):
        try:
            filter = request.data.get("filter", {})
            exclude = request.data.get("exclude", {})

            chart_per_area_data = BookletUser.objects.get_booklet_per_area(
                filter, exclude
            )
            chart_per_danger_data = BookletUser.objects.get_booklet_per_danger(
                filter, exclude
            )
            supervisor_info_data = self.get_supervisor_info()

            serializer_data = {
                "chart_per_area_data": chart_per_area_data,
                "chart_per_danger_data": chart_per_danger_data,
                "supervisor_info_data": supervisor_info_data,
            }

            return Resp(
                data_=serializer_data,
            ).send()

        except:
            tb = traceback.format_exc()
            print(tb)
            return Resp(
                msg_=tb, status_=False, code_=status.HTTP_400_BAD_REQUEST
            ).send()

    def get_supervisor_info(self):
        try:
            supervisors = User.objects.filter(role=User.Role.SUPERVISOR)
            supervisor_info = []

            for supervisor in supervisors:
                booklet_user_count = BookletUser.objects.filter(
                    user_supervisor=supervisor, status=BookletUser.STAND_BY
                ).count()
                supervisor_data = {
                    "supervisor": f"{supervisor.first_name} {supervisor.last_name}",
                    "booklet_user_standby_count": booklet_user_count,
                }
                supervisor_info.append(supervisor_data)

            return supervisor_info

        except:
            tb = traceback.format_exc()
            print(tb)
            return Resp(
                msg_=tb, status_=False, code_=status.HTTP_400_BAD_REQUEST
            ).send()


class ExportAllPowerBI(APIView):
    authentication_classes = []  # Remove all authentication classes
    permission_classes = [AllowAny]

    def get(self, request, *args, **kwargs):
        # Filtrar usuarios con role 'WORKER' y obtener supervisor si existe
        users = User.objects.filter(role=User.Role.WORKER)
        serialized_users = []
        for user in users:
            serialized_user = {
                "id": user.id,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "middle_name": user.middle_name,
                "dni": user.dni,
                "area": user.area.name if user.area else None,
                "role": user.role,
            }
            serialized_users.append(serialized_user)

        # Filtrar usuarios con role 'SUPERVISOR'
        supervisors = User.objects.filter(role=User.Role.SUPERVISOR)
        serialized_supervisors = []
        for supervisor in supervisors:
            serialized_supervisor = {
                "id": supervisor.id,
                "first_name": supervisor.first_name,
                "last_name": supervisor.last_name,
                "middle_name": supervisor.middle_name,
                "dni": supervisor.dni,
                "area": supervisor.area.name if supervisor.area else None,
                "role": supervisor.role,
            }
            serialized_supervisors.append(serialized_supervisor)

        # Obtener todos los registros de BookletUser
        booklet_users = BookletUser.objects.all()
        serialized_booklet_users = []
        for booklet_user in booklet_users:
            serialized_booklet_user = {
                "id": booklet_user.id,
                "booklet": booklet_user.booklet.name,
                "user_id": booklet_user.user.id,
                "user_first_name": booklet_user.user.first_name,
                "user_last_name": booklet_user.user.last_name,
                "user_middle_name": booklet_user.user.middle_name,
                "user_dni": booklet_user.user.dni,
                "user_area": (
                    booklet_user.user.area.name if booklet_user.user.area else None
                ),
                "user_role": booklet_user.user.role,
                "user_supervisor_id": (
                    booklet_user.user_supervisor.id
                    if booklet_user.user_supervisor
                    else None
                ),
                "user_supervisor_first_name": (
                    booklet_user.user_supervisor.first_name
                    if booklet_user.user_supervisor
                    else None
                ),
                "user_supervisor_last_name": (
                    booklet_user.user_supervisor.last_name
                    if booklet_user.user_supervisor
                    else None
                ),
                "user_supervisor_middle_name": (
                    booklet_user.user_supervisor.middle_name
                    if booklet_user.user_supervisor
                    else None
                ),
                "user_supervisor_dni": (
                    booklet_user.user_supervisor.dni
                    if booklet_user.user_supervisor
                    else None
                ),
                "user_supervisor_area": (
                    booklet_user.user_supervisor.area.name
                    if booklet_user.user_supervisor
                    and booklet_user.user_supervisor.area
                    else None
                ),
                "user_supervisor_role": (
                    booklet_user.user_supervisor.role
                    if booklet_user.user_supervisor
                    else None
                ),
                "date": booklet_user.date,
                "time": booklet_user.time,
                "geo_latitud": booklet_user.geo_latitud,
                "geo_longitud": booklet_user.geo_longitud,
                "geo_altura": booklet_user.geo_altura,
                "status": booklet_user.status,
            }
            serialized_booklet_users.append(serialized_booklet_user)

        data = serialized_users + serialized_supervisors + serialized_booklet_users
        return Response(data)


class UserPowerBIView(APIView):
    authentication_classes = []  # Remove all authentication classes
    permission_classes = [AllowAny]

    def get(self, request, *args, **kwargs):
        # Filtrar usuarios con role 'WORKER'
        users = User.objects.filter(role=User.Role.WORKER)
        serialized_users = []
        for user in users:
            serialized_user = {
                "id": user.id,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "middle_name": user.middle_name,
                "dni": user.dni,
                "area": user.area.name if user.area else None,
                "guard": user.guard.name if user.guard else None,
                "role": user.role,
            }
            serialized_users.append(serialized_user)
        return Response(serialized_users)


class BookletUserPowerBIView(APIView):
    authentication_classes = []  # Remove all authentication classes
    permission_classes = [AllowAny]

    def get(self, request, *args, **kwargs):
        # Obtener todos los registros de BookletUser
        booklet_users = (
            BookletUser.objects.prefetch_related(
                "user", "user_supervisor", "user__area", "user_supervisor__area"
            )
            .annotate(
                booklet_name=F("booklet__name"),
                user_first_name=F("user__first_name"),
                user_last_name=F("user__last_name"),
                user_middle_name=F("user__middle_name"),
                user_dni=F("user__dni"),
                user_area_name=F("user__area__name"),
                user_role=F("user__role"),
                user_supervisor_first_name=F("user_supervisor__first_name"),
                user_supervisor_last_name=F("user_supervisor__last_name"),
                user_supervisor_middle_name=F("user_supervisor__middle_name"),
                user_supervisor_dni=F("user_supervisor__dni"),
                user_supervisor_area=F("user_supervisor__area__name"),
                user_supervisor_role=F("user_supervisor__role"),
            )
            .values(
                "id",
                "booklet_name",
                "user_id",
                "user_first_name",
                "user_last_name",
                "user_middle_name",
                "user_dni",
                "user_area_name",
                "user_role",
                "user_supervisor_id",
                "user_supervisor_first_name",
                "user_supervisor_last_name",
                "user_supervisor_middle_name",
                "user_supervisor_dni",
                "user_supervisor_area",
                "user_supervisor_role",
                "date",
                "time",
                "geo_latitud",
                "geo_longitud",
                "geo_altura",
                "status",
            )
        )

        return Response(booklet_users)


class SupervisorPowerBIView(APIView):
    authentication_classes = []  # Remove all authentication classes
    permission_classes = [AllowAny]

    def get(self, request, *args, **kwargs):
        # Filtrar usuarios con role 'SUPERVISOR'
        supervisors = User.objects.filter(role=User.Role.SUPERVISOR)
        serialized_supervisors = []
        for supervisor in supervisors:
            serialized_supervisor = {
                "id": supervisor.id,
                "first_name": supervisor.first_name,
                "last_name": supervisor.last_name,
                "middle_name": supervisor.middle_name,
                "dni": supervisor.dni,
                "area": supervisor.area.name if supervisor.area else None,
                "guard": supervisor.guard.name if supervisor.guard else None,
                "role": supervisor.role,
            }
            serialized_supervisors.append(serialized_supervisor)
        return Response(serialized_supervisors)

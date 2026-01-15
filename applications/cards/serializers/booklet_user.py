from rest_framework import serializers
from applications.cards.models import BookletUser
from applications.users.models import OperatorSupervisor
from applications.cards.serializers.booklet import BookletSerializerRequest
from applications.users.serializers.user import UserSerializerRequest
from applications.cards.serializers.location import LocationSerializerRequest

class BookletUserSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = BookletUser
        fields = "__all__"

class BookletUserSerializerResponse(serializers.ModelSerializer):
    booklet_model = BookletSerializerRequest(source="booklet")
    user_model = UserSerializerRequest(source="user")
    user_supervisor_model = UserSerializerRequest(source="user_supervisor")
    location_model = LocationSerializerRequest(source="location")
    booklet_name = serializers.CharField(source='booklet.name')
    
    user_full_name = serializers.SerializerMethodField()
    supervisor_full_name = serializers.SerializerMethodField()

    def get_user_full_name(self, obj):
        user = obj.user
        if user.first_name and user.last_name:
            full_name = " ".join(filter(None, [user.first_name, user.middle_name, user.last_name]))
            return full_name.strip()
        elif user.first_name:
            return user.first_name.strip()
        elif user.last_name:
            return user.last_name.strip()
        else:
            return ""

    def get_supervisor_full_name(self, obj):
        operator_supervisor = OperatorSupervisor.objects.filter(operator=obj.user).first()
        if operator_supervisor:
            supervisor = operator_supervisor.supervisor
            if supervisor.first_name and supervisor.last_name:
                full_name = " ".join(filter(None, [supervisor.first_name, supervisor.middle_name, supervisor.last_name]))
                return full_name.strip()
            elif supervisor.first_name:
                return supervisor.first_name.strip()
            elif supervisor.last_name:
                return supervisor.last_name.strip()
        return None

    class Meta:
        model = BookletUser
        fields = "__all__"


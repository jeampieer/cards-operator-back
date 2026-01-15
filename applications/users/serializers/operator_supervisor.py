from rest_framework import serializers
from applications.users.models import OperatorSupervisor
from applications.users.serializers import UserSerializerRequest

class OperatorSupervisorSerializerRequest(serializers.ModelSerializer):
    class Meta:
        model = OperatorSupervisor
        fields = "__all__"

class OperatorSupervisorSerializerResponse(serializers.ModelSerializer):
    operator_model = UserSerializerRequest(source="operator")
    supervisor_model = UserSerializerRequest(source="supervisor")
    class Meta:
        model = OperatorSupervisor
        fields = "__all__"
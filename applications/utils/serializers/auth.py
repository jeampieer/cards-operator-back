from applications.users.models import User
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework.exceptions import AuthenticationFailed
from django.conf import settings

class CustomAuthTokenLoginSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        
        if not user.state:
            # Si el usuario está desactivado, lanzar una excepción de autenticación
            raise AuthenticationFailed('Usuario desactivado')

        token = super().get_token(user)

        # Add custom claims
        systemuser = User.objects.get(pk = user.id)
        token['user_role'] = systemuser.role
        # ...
        return token

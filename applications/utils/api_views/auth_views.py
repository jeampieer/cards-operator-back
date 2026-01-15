from applications.utils.serializers.auth import CustomAuthTokenLoginSerializer
from rest_framework_simplejwt.views import TokenViewBase

from rest_framework import status
from django.contrib.auth.models import User

# Create your views here.

class CustomTokenObtainPairView(TokenViewBase):
    serializer_class = CustomAuthTokenLoginSerializer

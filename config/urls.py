from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenRefreshView,
    TokenVerifyView
)
from applications.utils.api_views.auth_views import CustomTokenObtainPairView
from fcm_django.api.rest_framework import FCMDeviceAuthorizedViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('devices', FCMDeviceAuthorizedViewSet)

urlpatterns = [
    path('api/auth/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/auth/verify/', TokenVerifyView.as_view(), name='token_verify'),

    path('admin/', admin.site.urls),
    
    # module users
    path('api/users/', include('applications.users.urls', namespace='user_app')),

    # module management
    path('api/management/', include('applications.management.urls')),

    # module alcohol
    path('api/alcohol/', include('applications.alcohol.urls')),

    # moudle cards
    path('api/cards/', include('applications.cards.urls')),
    
    path('', include(router.urls)),
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    urlpatterns += [
        path('__debug__/', include('debug_toolbar.urls')),
    ]


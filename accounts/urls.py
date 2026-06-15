from django.urls import path

from rest_framework_simplejwt.views import TokenRefreshView, TokenVerifyView
from .views import (
    RegisterView,
    CustomTokenObtainPairView,
    LogoutView,
    MeView
)

urlpatterns = [
    path(
        'register/',
        RegisterView.as_view()
    ),

    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),

    # Проверка токена
    path('token/verify/', TokenVerifyView.as_view(), name='token-verify'),

    path(
        'login/',
        CustomTokenObtainPairView.as_view()
    ),

    path(
        'logout/',
        LogoutView.as_view()
    ),

    path(
        'me/',
        MeView.as_view()
    ),
]
from django.urls import path

from rest_framework_simplejwt.views import (
    TokenRefreshView,
    TokenVerifyView
)

from .views import (
    RegisterView,
    CustomTokenObtainPairView,
    LogoutView,
    MeView,
    DeleteAccountView
)

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', CustomTokenObtainPairView.as_view()),

    path(
        'token/verify/',
        TokenVerifyView.as_view(),
        name='token-verify'
    ),

    path(
        'token/refresh/',
        TokenRefreshView.as_view(),
        name='token-refresh'
    ),

    path('logout/', LogoutView.as_view()),
    path('me/', MeView.as_view()),
    path('delete/', DeleteAccountView.as_view()),
]
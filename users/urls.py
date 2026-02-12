from django.urls import path

from users.apps import UsersConfig
from users.views import UserCreateAPIView, LoginAPIView, LogoutView

app_name = UsersConfig.name

urlpatterns = [
    path('register/', UserCreateAPIView.as_view(), name='user_register'),
    path("login/", LoginAPIView.as_view(), name='login'),
    path("logout/", LogoutView.as_view(), name="logout"),
]

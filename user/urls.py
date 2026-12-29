from django.urls import path
from .views import Login, LogOut, ChangePassword

urlpatterns = [
    path('user/login/',Login.as_view()),
    path('user/logout/',LogOut.as_view()),
    path('user/change/password/',ChangePassword.as_view()),
]

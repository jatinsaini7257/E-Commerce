from django.urls import path
from .views import Registraion

urlpatterns = [
    path('customer/create/',Registraion.as_view()),
    
]

from django.urls import path
from .views import Registration

urlpatterns = [
    path('customer/create/',Registration.as_view()),
    
]

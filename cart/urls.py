from django.urls import path
from .views import CreateCart, GetCart, UpdateCart

urlpatterns = [
    path('cart/',CreateCart.as_view()),
    path('cart/get/',GetCart.as_view()),
    path('cart/update/<int:pk>/',UpdateCart.as_view()),
]

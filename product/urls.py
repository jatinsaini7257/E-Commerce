from django.urls import path
from .views import Create, Update, GetById, GetProducts, Review, Delete

urlpatterns = [
    path('product/create/',Create.as_view()),
    path('product/update/<int:pk>/',Update.as_view()),
    path('product/get/',GetProducts.as_view()),
    path('product/get/<int:pk>/',GetById.as_view()),
    path('product/review/<int:pk>/',Review.as_view()),
    path('product/delete/<int:pk>/',Delete.as_view()),
]

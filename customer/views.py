from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from . serializers import RegSerializer
from django.contrib.auth.models import User
from drf_spectacular.utils import extend_schema

@extend_schema(
    tags=['Register Customer'],
    summary='Make a customer account',
    request=RegSerializer
)
class Registraion(APIView):
    def post(self,request):
       
        serialzer=RegSerializer(data=request.data)
        if serialzer.is_valid():
            password=request.data['password']
            email=request.data['email']
            user=User.objects.create_user(
                username=email,
                password=password
            )
            serialzer.save(user=user)
            return Response('user create successfully',status=200)
        return Response(serialzer.errors)
    
# Create your views here.

from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from . serializers import RegSerializer
from django.contrib.auth.models import User
from rest_framework.permissions import AllowAny
from drf_spectacular.utils import extend_schema

@extend_schema(
    tags=['Register Customer'],
    summary='Make a customer account',
    request=RegSerializer
)
class Registration(APIView):
    permission_classes=[AllowAny]
    def post(self,request):
        serializer=RegSerializer(data=request.data)
        if serializer.is_valid():
            password=serializer.validated_data.pop('password')
            email=request.data['email']
            if User.objects.filter(username=email).exists():
                return Response({'error':'This Email is Already Exists'},status=status.HTTP_400_BAD_REQUEST)
            else:
               user=User.objects.create_user(
                username=email,
                password=password
                )
               serializer.save(user=user)
               return Response('user create successfully',status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# Create your views here.

from django.shortcuts import render
from .serializers import LoginSerializer 
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.authtoken.models import Token
from rest_framework.permissions  import IsAuthenticated
from django.contrib.auth.models import User
from drf_spectacular.utils import extend_schema

@extend_schema(
    tags=['Login User'],
    summary='Login Your Account',
    request=LoginSerializer
)
class Login(APIView):
    def post(self,request):
        serializer=LoginSerializer(data=request.data)
        if serializer.is_valid():
            username=request.data['username']
            password=request.data['password']
            user=User.objects.filter(username=username).first()
            if user.check_password(password):
                token, created=Token.objects.get_or_create(user=user)
                return Response({'message':'User Loged-In','token':token.key})
            return Response('Enter Valid Password')
        return Response(serializer.errors)
@extend_schema(
    tags=['Logout User'],
    summary='Logout Your Account',
)
class LogOut(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def post(self,request):
        token=request.user.auth_token
        token.delete()
        return Response('user Logged-Out')

@extend_schema(
    tags=['Change Password'],
    summary='To Change Account Password',
    description='Allows any Login user to change her password.'
)
class ChangePassword(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated] 
    def post(self,request):
           userid=request.user.id
           user=User.objects.filter(id=userid).first()
           new_password=request.data['password']
           old_password=user.password
           if user.check_password(new_password):
               return Response('old password and New password can not be same')
           else:
               user.set_password(new_password)
               user.save()
               return Response('Password Update Successfully')
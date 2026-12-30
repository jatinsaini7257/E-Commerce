from django.shortcuts import render
from .serializers import LoginSerializer 
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.authtoken.models import Token
from rest_framework.permissions  import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from drf_spectacular.utils import extend_schema
from rest_framework import status

@extend_schema(
    tags=['Login User'],
    summary='Login Your Account',
    request=LoginSerializer
)
class Login(APIView):
    permission_classes=[AllowAny]
    def post(self,request):
        serializer=LoginSerializer(data=request.data)
        if serializer.is_valid():
            username=request.data['username']
            password=request.data['password']
            user=User.objects.filter(username=username).first()
            if user is None:
                return Response({"error": "Invalid username or password"}, status=status.HTTP_401_UNAUTHORIZED)
            elif user.check_password(password):
                token, created=Token.objects.get_or_create(user=user)
                return Response({'message':'User Logged-In','token':token.key})
            return Response({'error':'Enter Valid Password'},status=status.HTTP_401_UNAUTHORIZED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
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
        return Response({'message':'user Logged-Out'},status=status.HTTP_200_OK)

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
           old_password=request.data.get('oldpassword')
           new_password=request.data.get('password')
           if not old_password or not new_password:
              return Response({'error': 'oldpassword and password are required'}, status=status.HTTP_400_BAD_REQUEST)
           if not user.check_password(old_password):
              return Response({"error": "Old password is wrong"}, status=status.HTTP_400_BAD_REQUEST)   
           if user.check_password(new_password):
               return Response({'message':'old password and New password can not be same'},status=status.HTTP_400_BAD_REQUEST)
           else:
               user.set_password(new_password)
               user.save()
               return Response({'success':'Password Update Successfully'},status=status.HTTP_202_ACCEPTED)
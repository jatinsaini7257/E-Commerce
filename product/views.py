from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated , AllowAny, IsAdminUser
from . serializers import CreateSerializer, UpdateSerializer, ReviewSerializer , GetSerializer
from rest_framework.views import APIView
from .models import Product
from drf_spectacular.utils import extend_schema

@extend_schema(
    tags=['Create Product'],
    summary='Create Your Product',
    request=CreateSerializer
)
class Create(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAdminUser] 
    def post(self,request):
        user=request.user
        print(user)
        serializer=CreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=user)
            return Response('Product Listed')
        return Response(serializer.errors)

@extend_schema(
    tags=['Update Product'],
    summary='Update Your Product Details',
    request=UpdateSerializer
)
class Update(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAdminUser]
    def post(self,request,pk):
        id=request.user.id
        products=Product.objects.filter(user=id)
        product=products.filter(id=pk).first()
        serializer=UpdateSerializer(product,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response('Product Updated')
        return Response(serializer.errors)
    
@extend_schema(
    tags=['Get Product'],
    summary='Get Only One Product Details',
    request=GetSerializer
)    
class GetById(APIView): 
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def get(self,request,pk):
        product=Product.objects.filter(id=pk).first()
        serializer=GetSerializer(product)
        return Response(serializer.data)

@extend_schema(
    tags=['All Product'],
    summary='All Product Details ',
    request=GetSerializer
)      
class GetProducts(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def get(self,request):
        products=Product.objects.all()
        serializer=GetSerializer(products, many=True)
        return Response(serializer.data)

@extend_schema(
    tags=['Delete Product'],
    summary='Delete Your Product',
)
class Delete(APIView):
    authentication_classes=[IsAdminUser]
    permission_classes=[IsAuthenticated]
    def get(self,request,pk):
        id=request.user.id
        products=Product.objects.filter(user=id)
        product=products.filter(id=pk).first()
        product.delete()
        return Response('Product Deleted')

@extend_schema(
    tags=['Review Product'],
    summary='Anyone can give Review',
    request=ReviewSerializer
)    
class Review(APIView):
        authentication_classes=[TokenAuthentication]
        permission_classes=[AllowAny]
        def post(self,request,pk):
            product=Product.objects.filter(id=pk).first()
            serializer=ReviewSerializer(product,data=request.data,partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response('Your Review is Saved')
            return Response(serializer.errors)

        
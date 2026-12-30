from django.shortcuts import render, get_object_or_404
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated , AllowAny, IsAdminUser
from . serializers import CreateSerializer, UpdateSerializer, ReviewSerializer , GetSerializer
from rest_framework.views import APIView
from .models import Product
from drf_spectacular.utils import extend_schema
from rest_framework import status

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
        serializer=CreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=user)
            return Response({'success':'Product Listed'},status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@extend_schema(
    tags=['Update Product'],
    summary='Update Your Product Details',
    request=UpdateSerializer
)
class Update(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAdminUser]
    def post(self,request,pk):
        Id=request.user.id
        product=get_object_or_404(Product,id=pk,user=Id)
        serializer=UpdateSerializer(product,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'success':'Product Updated'},status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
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
        if product is None:
            return Response({'error':'Product Not Found'},status=status.HTTP_404_NOT_FOUND)
        serializer=GetSerializer(product)
        return Response(serializer.data,status=status.HTTP_200_OK)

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
        return Response(serializer.data,status=status.HTTP_200_OK)

@extend_schema(
    tags=['Delete Product'],
    summary='Delete Your Product',
)
class Delete(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAdminUser]
    def delete(self,request,pk):
        id=request.user.id
        product=Product.objects.filter(user=id, id=pk).first()
        if product is not None:
           product.delete()
           return Response({'success':'Product Deleted'},status=status.HTTP_200_OK)
        return Response({"error": "Product Not Found"}, status=status.HTTP_404_NOT_FOUND)

@extend_schema(
    tags=['Review Product'],
    summary='Anyone can give Review',
    request=ReviewSerializer
)    
class Review(APIView):
        authentication_classes=[TokenAuthentication]
        permission_classes=[AllowAny]
        def post(self,request,pk):
            product=get_object_or_404(Product,id=pk)
            serializer=ReviewSerializer(product,data=request.data,partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({'message':'Your Review is Saved'},status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        
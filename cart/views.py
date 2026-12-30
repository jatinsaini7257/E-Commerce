from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated , AllowAny
from .serializer import GetSerializer, UpdateSerializer
from rest_framework.views import APIView
from .models import Cart, Cart_item
from product.models import Product
from drf_spectacular.utils import extend_schema, inline_serializer
from rest_framework import serializers
from rest_framework import status

@extend_schema(
    tags=['Create Cart'],
    summary='To add product in cart',
     request=inline_serializer(name='CreateCartRequest',fields={
            'product': serializers.IntegerField(),
            'add_to': serializers.BooleanField(),
            'quantity': serializers.IntegerField(default=1),
        }
    )
)
class CreateCart(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    def post(self,request):
        user=request.user
        cart, created=Cart.objects.get_or_create(user=user)
        quantity=request.data.get('quantity',1)
        add=request.data.get('add_to')
        if add is not True:
            return Response({'message':'if You want to add product in cart add_to must be True'},status=status.HTTP_400_BAD_REQUEST)
        product_id = request.data.get('product')
        product = Product.objects.filter(id=product_id).first()
        if product is None:
            return Response({'error':'Product does not exist'},status=status.HTTP_404_NOT_FOUND)
        else:
            item, created=Cart_item.objects.update_or_create(cart=cart,product=product, defaults={'add_to': True, 'quantity':quantity})
            return Response({'success':'Product is saved in cart'},status=status.HTTP_200_OK)

@extend_schema(
    tags=['GET CART'],
    summary='To Fetch all product in cart',
     request=GetSerializer
)
class GetCart(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    def get(self,request):
        user=request.user
        data=Cart_item.objects.filter(cart__user=request.user, add_to=True)
        serializers=GetSerializer(data, many=True)
        return Response(serializers.data,status=status.HTTP_200_OK)


@extend_schema(
    tags=['UPDATE CART'],
    summary='To Update given product in cart',
     request=UpdateSerializer
)
class UpdateCart(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    def post(self,request,pk):
        data=Cart_item.objects.filter(cart__user=request.user, id=pk).first()
        if data is None:
            return Response({'error': 'Cart item not found'}, status=status.HTTP_404_NOT_FOUND)
        serializers=UpdateSerializer(data,request.data,partial=True)
        if serializers.is_valid():
            serializers.save()
            return Response({'success':'Update Successfully'},status=status.HTTP_200_OK)
        return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)
    
        

# Create your views here.

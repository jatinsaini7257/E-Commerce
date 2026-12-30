from rest_framework import serializers
from . models import Product

class CreateSerializer(serializers.ModelSerializer):
    class Meta():
        model=Product
        fields=['name','description','price']

class UpdateSerializer(serializers.ModelSerializer):
    class Meta():
        model=Product
        fields=['name','description','price']


class GetSerializer(serializers.ModelSerializer):
    class Meta():
        model=Product
        fields='__all__'


class ReviewSerializer(serializers.ModelSerializer):
    class Meta():
        model=Product
        fields=['review']


from rest_framework import serializers
from . models import Cart_item

class GetSerializer(serializers.ModelSerializer):
    class Meta():
        model=Cart_item
        fields='__all__'

class UpdateSerializer(serializers.ModelSerializer):
    class Meta():
        model=Cart_item
        fields=['add_to','quantity']
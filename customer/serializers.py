from rest_framework import serializers
from .models import Profile

class RegSerializer(serializers.ModelSerializer):
    class Meta():
        model=Profile
        fields=['name','email','mobile','password']
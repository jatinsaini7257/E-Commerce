from rest_framework import serializers
from .models import Profile

class RegSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta():
        model=Profile
        fields=['name','email','mobile','password']
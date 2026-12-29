from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    mobile=models.IntegerField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True , auto_now_add=False)
# Create your models here.

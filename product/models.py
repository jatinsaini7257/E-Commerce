from django.db import models
from django.contrib.auth.models import User

class Product(models.Model):
    name=models.CharField(max_length=20)
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    price=models.DecimalField(max_digits=10 ,decimal_places=2)
    description=models.TextField()
    review=models.TextField(null=True, blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True , auto_now_add=False)



# Create your models here.

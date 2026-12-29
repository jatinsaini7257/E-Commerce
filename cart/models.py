from django.db import models
from product.models import Product
from django .contrib.auth.models import User
class Cart(models.Model):
     user=models.OneToOneField(User, on_delete=models.CASCADE)
     

class Cart_item(models.Model):
     cart=models.ForeignKey(Cart, on_delete=models.CASCADE)   
     add_to=models.BooleanField(default=False)  
     product = models.ForeignKey(Product, on_delete=models.CASCADE)
     quantity = models.PositiveIntegerField(default=1)
# Create your models here.

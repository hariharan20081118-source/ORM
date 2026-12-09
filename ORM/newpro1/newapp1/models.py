from django.db import models

# Create your models here.
class foodorder(models.Model):
    customer_name = models.CharField()
    food_item = models.CharField()
    quantity = models.IntegerField()
    price = models.IntegerField()
    is_delivered = models.BooleanField()
    if is_delivered==True:
       print("Yes")
    else:
       print("No")
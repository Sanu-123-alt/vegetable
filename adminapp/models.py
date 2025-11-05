from django.db import models

# Create your models here.

class vegetables(models.Model):
    name=models.CharField(max_length=100)
    weight=models.IntegerField()
    price=models.IntegerField()
    image=models.ImageField(upload_to="images",null=True,blank=True)

class carbooking(models.Model):
    fullname=models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.IntegerField()
    car=models.CharField()
    driver=models.CharField()
    pickup=models.DateField()
    dropoff=models.DateField()
    location=models.CharField(max_length=100)
    car_image=models.ImageField(upload_to="images",default="null")






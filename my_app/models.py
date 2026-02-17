from django.db import models

# Create your models here.
class Form(models.Model):
    Name=models.CharField(max_length=50,default="")
    Age=models.IntegerField(max_length=50,default="")
    Address=models.CharField(max_length=100,default="")
    Email=models.EmailField(max_length=254,default="")
    Contact=models.IntegerField(max_length=100,default="")
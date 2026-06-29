from django.db import models

# Create your models here.
class Sch(models.Model):
    name=models.CharField(max_length=50)
class Person(models.Model):
    name=models.CharField(max_length=40)
    email=models.CharField(max_length=50)
    age=models.IntegerField()
    image=models.ImageField()
    sch= models.ForeignKey(Sch,on_delete=models.CASCADE,null=True)

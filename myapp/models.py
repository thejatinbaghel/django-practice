from django.db import models

# Create your models here.

class Emp(models.Model):
    firstname = models.CharField(max_length=50)
    lastname = models.CharField(max_length=50)
    salary = models.IntegerField()
    def __str__(self):
        return f'{self.firstname} {self.lastname}'
    
class User(models.Model):
    username = models.CharField(max_length=30, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=30)

class Blogpost(models.Model):
    title = models.CharField(max_length=50)
    post = models.CharField(max_length=500, default="")
    thumbnail = models.ImageField(upload_to="images/", null=True, blank=True )
    def __str__(self):
        return self.title   
    









class Users(models.Model):
    username = models.CharField(max_length=30, unique=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=30)
    sec_qure = models.CharField()
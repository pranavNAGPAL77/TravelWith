from django.db import models
from django.contrib.auth.models import User
class Userdetails(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_no = models.CharField(max_length=11, unique=True)
    sourcestation = models.CharField(max_length=100, default='name')
    destinationstation = models.CharField(max_length=500, default='name')
    train_no = models.CharField(max_length=500, default=" value")
    journeystartdate = models.DateField(null=True, blank=True)
    arrivaltime = models.TimeField(null=True, blank=True)
    destinationtime = models.TimeField(null=True, blank=True)
    journeyenddate = models.DateField(null=True, blank=True)
    def __str__(self):
        return self.user.username

class Station(models.Model):
    name = models.CharField(max_length=100,unique=True)
    code = models.CharField(max_length=100,unique=True)
    def __str__(self):
        return f"{self.name} - {self.stationcode}"

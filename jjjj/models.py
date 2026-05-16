from django.db import models

# Create your models here.

class telfon(models.Model):
    ati = models.IntegerField()
    familya = models.CharField(max_length=1000)
    telefon_nomer = models.IntegerField()
class adminn(models.Model):
    ati_admini = models.CharField(max_length=100)
    famila = models.CharField(max_length=100)
    telefon_nomer = models.IntegerField()
    email = models.EmailField()
class users (models.Model):
    ati = models.CharField(max_length=100)
    famila = models.CharField(max_length=1000)
    telefon_nomer = models.IntegerField()
    email = models.EmailField()
    
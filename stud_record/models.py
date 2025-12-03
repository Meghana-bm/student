from django.db import models

# Create your models here.

class Studentmodel(models.Model):

    name = models.CharField(max_length=30)

    roll_no = models.IntegerField()

    dept = models.CharField(max_length=30)

    email =models.EmailField()

    marks = models.IntegerField()

from django.contrib.auth import get_user_model
from django.db import models
from enum import Enum

class Profile(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=12, blank=True)
    city = models.CharField(max_length=60, blank=True)
    address = models.CharField(max_length=150, blank=True)
    birth_day = models.DateField(blank=True)


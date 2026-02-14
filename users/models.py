from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES=(('Owner','owner'),
                  ('Member','member'))
    role=models.CharField(max_length=100,choices=ROLE_CHOICES)
    
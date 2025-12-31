from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    USER_ROLE_CHOICES=(
        ('admin','Admin'),
        ('doctor','Doctor'),
        ('patient','Patient'),
    )

    role=models.CharField(max_length=100,choices=USER_ROLE_CHOICES)

    def __str__(self):
        return f"{self.username}-{self.role}"
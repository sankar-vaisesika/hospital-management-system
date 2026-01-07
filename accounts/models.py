from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):   #Custom User model that extends the default Django AbstractUser
    #role field is to differentiate between Admins,Doctors and Patients
    USER_ROLE_CHOICES=(
        ('admin','Admin'),
        ('doctor','Doctor'),
        ('patient','Patient'),
    )

    #field to store user's system role and what panel the user can access
    role=models.CharField(max_length=100,choices=USER_ROLE_CHOICES)

    def __str__(self):
        #returns a string representation with username and user's role
        return f"{self.username}-{self.role}"
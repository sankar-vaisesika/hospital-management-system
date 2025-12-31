from django.db import models
from django.conf import settings

# Create your models here.

User=settings.AUTH_USER_MODEL   

class PatientProfile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="patient_profile")
    gender =models.CharField(max_length=10)
    age= models.PositiveIntegerField()

    def __str__(self):
        return self.user.username
    
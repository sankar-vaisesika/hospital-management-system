from django.db import models
from django.conf import settings
# Create your models here.

User=settings.AUTH_USER_MODEL

class DoctorProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name="doctor_profile")
    department = models.CharField(max_length=100)
    experience = models.PositiveIntegerField()
    consultation_fee = models.DecimalField(max_digits=6,decimal_places=2)
    specialist_in = models.CharField(max_length=100)    

    def __str__(self):
        return self.user.username
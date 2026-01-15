from django.db import models
from django.conf import settings
from doctors.models import DoctorProfile
from patients.models import PatientProfile
# Create your models here.

User=settings.AUTH_USER_MODEL

class Appointment(models.Model):

    STATUS_CHOICES=(
        ('requested','Requested'),
        ('completed','Completed'),
        ('cancelled','Cancelled'),
        ('approved','Approved'),
    )

    patient=models.ForeignKey(PatientProfile,on_delete=models.CASCADE,related_name="appointments")
    department=models.CharField(max_length=100)
    doctor=models.ForeignKey(DoctorProfile,on_delete=models.SET_NULL,null=True,blank=True,related_name="appointments")
    appointment_time=models.TimeField()
    appointment_date=models.DateField()
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='requested')
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.user.username} -> {self.doctor.user.username}"


from django.db import models
from patients.models import PatientProfile
# Create your models here.

class Subscription(models.Model):
    PLAN_CHOICES=(
        ('basic','Basic'),
        ('standard','Standard'),
        ('premium','Premium'),
    )
    plan=models.CharField(max_length=20,choices=PLAN_CHOICES)
    patient=models.ForeignKey(PatientProfile,on_delete=models.CASCADE,related_name="subscription")
    start_date=models.DateField()
    end_date=models.DateField()
    is_active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.user.username} - {self.plan}"
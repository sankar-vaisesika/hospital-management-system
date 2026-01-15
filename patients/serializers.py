from rest_framework import serializers
from patients.models import PatientProfile

class PatientProfileSerializer(serializers.ModelSerializer):
    user=serializers.StringRelatedField(read_only=True)     #used to represend as string instead of database ID

    class Meta:
        model=PatientProfile
        fields="__all__"
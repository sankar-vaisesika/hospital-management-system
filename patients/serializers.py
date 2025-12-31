from rest_framework import serializers
from patients.models import PatientProfile

class PatientProfileSerializer(serializers.ModelSerializer):
    user=serializers.StringRelatedField(read_only=True)

    class Meta:
        model=PatientProfile
        fields="__all__"
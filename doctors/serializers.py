from rest_framework import serializers
from doctors.models import DoctorProfile

class DoctorProfileSerializer(serializers.ModelSerializer):
    user=serializers.StringRelatedField(read_only=True)

    class Meta:
        model=DoctorProfile
        fields="__all__"
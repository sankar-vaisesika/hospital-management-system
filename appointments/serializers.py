from rest_framework import serializers
from appointments.models import Appointment

class AppointmentSerializer(serializers.ModelSerializer):
    patient=serializers.StringRelatedField(read_only=True)  #used to represend as string instead of database ID
    doctor=serializers.StringRelatedField(read_only=True)   #used to represend as string instead of database ID

    class Meta:
        model=Appointment
        fields="__all__"
    
    def get_doctor(self,obj):
        return str(obj.doctor) if obj.doctor else "Not assigned yet"
    
class AppointmentRequestSerializer(serializers.Serializer):
    department=serializers.CharField()
    appointment_date=serializers.DateField()
    appointment_time=serializers.TimeField()
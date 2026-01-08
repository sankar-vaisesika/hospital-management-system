from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView

from appointments.models import Appointment
from doctors.models import DoctorProfile
from appointments.serializers import AppointmentSerializer

# Create your views here.
class BookAppointmentAPIView(APIView):
    """
    Handles the creation of a new appointment between a Doctor and patient
    """

    authentication_classes=[IsAuthenticated]

    def post(self,request,*args,**kwargs):
        if request.user.role!="patient":
            return Response({"error":"Access Denied:Only patients can book appointments"},status=status.HTTP_404_NOT_FOUND)
        #retriving doctor id from request payload
        doctor_id=DoctorProfile.objects.get("doctor_id")

        try:
            doctor=DoctorProfile.objects.get(id=doctor_id)
        except DoctorProfile.DoesNotExist:
            return Response({"error":"Doctor not found"},status=status.HTTP_404_NOT_FOUND)
        
        appointment=Appointment.object.create(
            doctor=doctor,
            patient=request.user.patient_profile,
            appointment_date=request.data.get("appointment_date"),
            appointment_time=request.data.get("appointment_time")
            )

        serializer_instance=AppointmentSerializer(appointment)
        return Response(serializer_instance.data,status=status.HTTP_201_CREATED)
    
class PatientAppointmentListAPIView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self,request,*args,**kwargs):
        if request.user.role!="patient":
            return Response({"error":"Access denied"},status=status.HTTP_403_FORBIDDEN)
        
        appointments=Appointment.objects.filter(patient=request.user.patient_profile)
        serializer_instance=AppointmentSerializer(appointments,many=True)
        return Response(serializer_instance.data)
    
class DoctorAppointmentListAPIView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request,*args,**kwargs):
        if request.user.role!="doctor":
            return Response({"error":"Access denied"},status=status.HTTP_403_FORBIDDEN)
        
        appointments=Appointment.objects.filter(doctor=request.user.doctor_profile)
        serializer_instance=AppointmentSerializer(appointments,many=True)
        return Response(serializer_instance.data)
    
class DoctorUpdateAppointmentStatusAPIView(APIView):
    permission_classes=[IsAuthenticated]
    def put(self,request,*args,**kwargs):
        if request.user.role!="doctor":
            return Response({"error":"Access denied"},status=status.HTTP_403_FORBIDDEN)
        id=kwargs.get("pk")
        appointment=Appointment.objects.get(id=id,doctor=request.user.doctor_profile)

        appointment.status=request.data.get("status")
        appointment.save()
        serializer_instance=AppointmentSerializer(appointment)
        return Response(serializer_instance.data)


class AdminAppointmentListAPIView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request,*args,**kwargs):
        if request.user.role!="admin":
            return Response({"error":"Access Denied"},status=status.HTTP_403_FORBIDDEN)
        
        appointment=Appointment.objects.all()
        serializer_instance=AppointmentSerializer(appointment,many=True)
        return Response(serializer_instance.data)

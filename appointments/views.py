from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from datetime import date
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from subscription.models import Subscription
from appointments.models import Appointment
from doctors.models import DoctorProfile
from appointments.serializers import AppointmentSerializer,AppointmentRequestSerializer

# Create your views here.
# class BookAppointmentAPIView(APIView):
#     """
#     Handles the creation of a new appointment between a Doctor and patient
    
#     Request body:{
#                 "doctor_id": 3,
#                 "appointment_date": "2026-01-20",
#                 "appointment_time": "10:30"
#                 }
#     Response body:{
#                 "id": 12,
#                 "patient": "patient1-patient",
#                 "doctor": "drjohn-doctor",
#                 "appointment_date": "2026-01-20",
#                 "appointment_time": "10:30:00",
#                 "status": "pending",
#                 "created_at": "2026-01-12T09:45:30.123456"
#                 }
#     """

#     authentication_classes=[IsAuthenticated]

#     def post(self,request,*args,**kwargs):
#         if request.user.role!="patient":
#             return Response({"error":"Access Denied:Only patients can book appointments"},status=status.HTTP_404_NOT_FOUND)

#         patient=request.user.patient_profile
#         subscription=Subscription.objects.filter(
#             patient=patient,
#             is_active=True,
#         ).first()

#         if not subscription:
#                 return Response({"error":"active subscription needed"},status=status.HTTP_403_FORBIDDEN)
        
#         serializer_instance=AppointmentSerializer(data=request.data)
#         appointment_date=serializer_instance.validated_data['appointment_date']
#         doctor_id=serializer_instance.validated_data['doctor_id']
#         try:
#             doctor=DoctorProfile.objects.get(id=doctor_id)
#         except DoctorProfile.DoesNotExist:
#             return Response({"error":"Doctor not found"},status=status.HTTP_404_NOT_FOUND)
        
#         appointment=Appointment.objects.create(
#             patient=patient,
#             doctor=doctor,
#             appointment_date=appointment_date,
#             appointment_time=serializer_instance.validated_data['appointment_time'],
#             status='pending'
#         )
#         return Response(serializer_instance(appointment).data,status=status.HTTP_201_CREATED)
    
class AppointmentRequestAPIView(APIView):
    """
    Patient requests an appointment for specific department

    Example Request:
    POST /api/appointments/request/
    {
        "department": "Cardiology",
        "appointment_date": "2026-05-20",
        "appointment_time": "14:30:00"
    }

    Example Response (201 Created):
    {
        "message": "Appointment request submitted successfully"
    }
    """

    permission_classes=[IsAuthenticated]

    def post(self,request,*args,**kwargs):
        if request.user.role!="patient":
            return Response({"error":"Access Denied"},status=status.HTTP_403_FORBIDDEN)
        patient=request.user.patient_profile
        if not Subscription.objects.filter(patient=patient,is_active=True).exists():
            return Response({"error":"subscription required"},status=status.HTTP_403_FORBIDDEN)
        serializer_instance=AppointmentRequestSerializer(data=request.data)
        if serializer_instance.is_valid():
            app_date=serializer_instance.validated_data["appointment_date"]
            if app_date<date.today():
                return Response({"error":"appointment date cannot be in the past"},status=status.HTTP_400_BAD_REQUEST)
        

            Appointment.objects.create(
                patient=patient,
                department=serializer_instance.validated_data["department"],
                appointment_time=serializer_instance.validated_data["appointment_time"],
                appointment_date=serializer_instance.validated_data["appointment_date"],
                status="requested", #intially it will be requested till appointment is confirmed/cancelled
            )

            return Response({"message":"Appointment request submitted"},status=status.HTTP_201_CREATED)
    
        return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)


    
class DoctorAppointmentRequestAPIView(APIView):
    """
    Doctor view available requests in the department
    Only shows 'requested' status where no doctor is currently assigned.
    Example Response (200 OK):
    [
        {
            "id": 101,
            "patient": "alice_smith",
            "department": "Cardiology",
            "appointment_date": "2026-05-20",
            "appointment_time": "14:30:00",
            "status": "requested"
        }
    ]
    """
    permission_classes=[IsAuthenticated]

    def get(self,request,*args,**kwargs):
        if request.user.role!="doctor":
            return Response({"error":"Access denied"},status=status.HTTP_403_FORBIDDEN)
        doctor=request.user.doctor_profile
        appointments=Appointment.objects.filter(department=doctor.department,status="requested",doctor__isnull=True)
        serializer_instance=AppointmentSerializer(appointments,many=True)
        return Response(serializer_instance.data)
    

    
class DoctorApproveAppointmentAPIView(APIView):
    """
    Doctor approve the appointment
    Example Request:
    PUT /api/appointments/approve/101/

    Example Response (200 OK):
    {
        "message": "Appointment approved and assigned to you"
    }

    """
    permission_classes=[IsAuthenticated]
    def put(self,request,*args,**kwargs):
        if request.user.role!="doctor":
            return Response({"error":"Access denied"},status=status.HTTP_403_FORBIDDEN)
        doctor=request.user.doctor_profile
        id=kwargs.get("pk")
        try:
            appointment=Appointment.objects.get(
                id=id,
                status="requested",
                doctor__isnull=True
            )
        except Appointment.DoesNotExist:
            return Response({"error":"Appointment not available"},status=status.HTTP_404_NOT_FOUND)
        
        appointment.doctor=doctor
        appointment.status="approved"
        appointment.save()

        return Response({'message':"Appointment approved"})
    
class PatientAppointmentsAPIView(APIView):
    """
    Patient views their own appointment history/status.
    Example Response (200 OK):
    [
        {
            "id": 101,
            "doctor": "Dr. John Doe",
            "appointment_date": "2026-05-20",
            "status": "approved"
        }
    ]    
    """
    permission_classes=[IsAuthenticated]
    def get(self,request,*args,**kwargs):
        if request.user.role!="patient":
            return Response({"error":"Access Denied"},status=status.HTTP_403_FORBIDDEN)
        
        patient=request.user.patient_profile
        appointment=Appointment.objects.filter(patient=patient)
        serializer_instance=AppointmentSerializer(appointment,many=True)
        return Response(serializer_instance.data)


class AdminAppointmentListAPIView(APIView):
    """
    Master view for administrators to monitor all system appointments.
    Example response:

    [
    {
        "id": 12,
        "patient": "alice_walker",
        "doctor": "Dr. James Wilson",
        "status": "approved"
    },
    {
        "id": 13,
        "patient": "robert_miller",
        "doctor": null,
        "status": "requested"
    }
]

    """
    permission_classes=[IsAuthenticated]
    def get(self,request,*args,**kwargs):
        if request.user.role!="admin":
            return Response({"error":"Access Denied"},status=status.HTTP_403_FORBIDDEN)
        
        appointment=Appointment.objects.all()
        serializer_instance=AppointmentSerializer(appointment,many=True)
        return Response(serializer_instance.data)

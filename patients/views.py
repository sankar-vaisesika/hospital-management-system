from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from patients.serializers import PatientProfileSerializer
from patients.models import PatientProfile
# Create your views here.


class PatientProfileAPIView(APIView):
    """
    Retrieves the profile data of currently authenticated patient
    """
    permission_classes=[IsAuthenticated]

    def get(self,request,*args,**kwargs):

        if request.user.role!="patient":
            return Response({"error":"Access Denied"})
        
        # Access the related PatientProfile instance via the OneToOne relationship
        serializer_instance=PatientProfileSerializer(request.user.patient_profile)
        return Response(serializer_instance.data)
    
class PatientUpdateProfileAPIView(APIView):
    """
    Updates the profile of currently logged-in patient
    """
    permission_classes=[IsAuthenticated]

    def put(self,request,*args,**kwargs):
        if request.user.role!="patient":
            return Response({"error":"Access denied"})
        
        profile=request.user.patient_profile
        serializer_instance=PatientProfileSerializer(profile,data=request.data,partial=True)

        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data)
        
        return Response(serializer_instance.errors)

class PatientListAPIView(APIView):
    """
    Admin view to list all patients in the system
    """
    permission_classes=[IsAuthenticated]

    def get(self,request,*args,**kwargs):
        if request.user.role!="admin":
            return Response({"error":"Admin only"})
        
        patients=PatientProfile.objects.all()
        serializer_instance=PatientProfileSerializer(patients,many=True)

        return Response(serializer_instance.data)
    
class PatientDeleteAPIView(APIView):
    """
    Admin control to delete a patient account by ID"""
    permission_classes=[IsAuthenticated]

    def delete(self,request,*args,**kwargs):
        if request.user.role!="admin":
            return Response({"error":"Admin only"})
        id=kwargs.get("pk")
        try:
            patient=PatientProfile.objects.get(id=id)
        except PatientProfile.DoesNotExist:
            return Response({"error":"Patient not found"},status=status.HTTP_403_FORBIDDEN)
        patient.user.delete()
        return Response({"message":"Patient deleted"})    

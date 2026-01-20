from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from doctors.models import DoctorProfile
from doctors.serializers import DoctorProfileSerializer

# Create your views here.

class DoctorProfileAPIView(APIView):
    """
    Retrieve the profile of currently logged-in doctor
    """
    permission_classes=[IsAuthenticated]

    def get(self,request,*args,**kwargs):
        if request.user.role!="doctor":
            return Response({"error":"Access denied"},status=status.HTTP_403_FORBIDDEN)
        
        profile=request.user.doctor_profile
        serializer_instance=DoctorProfileSerializer(profile)
        return Response(serializer_instance.data)
    
class DoctorUpdateProfileAPIView(APIView):
    permission_classes=[IsAuthenticated]
    def put(self,request,*args,**kwargs):
        if request.user.role!="doctor":
            return Response({"error":"Access denied"},status=status.HTTP_403_FORBIDDEN)
        
        profile=request.user.doctor_profile
        #partial=True allows for PATCH-like behaviour
        serializer_instance=DoctorProfileSerializer(profile,data=request.data,partial=True)

        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_200_OK)
        
        return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)
    
class DoctorDetailAPIView(APIView):
    """
    Public view to retrieve a specific doctor's profile by ID
    """
    def get(self,request,*args,**kwargs):
        id=kwargs.get("pk")
        try:
            doctor=DoctorProfile.objects.get(id=id)
        except DoctorProfile.DoesNotExist:
            return Response({"error":"Doctor not found"},status=status.HTTP_404_NOT_FOUND)
        
        serializer_instance=DoctorProfileSerializer(doctor)
        return Response(serializer_instance.data)

class DoctorListAPIView(APIView):
    """
    Public view to list all registered doctors
    """
    def get(self,request,*args,**kwargs):
        doctors=DoctorProfile.objects.all()
        #many=True informs the serializer to handle a list of objects
        serializer_instance=DoctorProfileSerializer(doctors,many=True)
        return Response(serializer_instance.data)
    
class DoctorDeleteAPIView(APIView):
    """
    Admin control to delete a particular doctor
    """
    permission_classes=[IsAuthenticated]

    def delete(self,request,*args,**kwargs):
        if request.user.role!="admin":
            return Response({"error":"Admin only"},status=status.HTTP_403_FORBIDDEN)
        id=kwargs.get("pk")
        try:
            doctor=DoctorProfile.objects.get(id=id)
        except DoctorProfile.DoesNotExist:
            return Response({"error":"Doctor not found"},status=status.HTTP_404_NOT_FOUND)
        
        doctor.user.delete()

        return Response({"message":"Doctor deleted"},status=status.HTTP_204_NO_CONTENT)

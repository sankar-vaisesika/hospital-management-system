from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from doctors.models import DoctorProfile
from doctors.serializers import DoctorProfileSerializer

# Create your views here.

class DoctorProfileAPIView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self,request,*args,**kwargs):
        # if request.user.role!="doctor":
        #     return Response({"error":"Access denied"})
        
        profile=request.user.doctor_profile
        serializer_instance=DoctorProfileSerializer(profile)
        return Response(serializer_instance.data)
    
    def put(self,request,*args,**kwargs):
        if request.user.role!="doctor":
            return Response({"error":"Access method"})
        
        profile=request.user.doctor_profile
        serializer_instance=DoctorProfileSerializer(profile,data=request.data,partial=True)

        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data)
        
        return Response(serializer_instance.errors)

class DoctorListAPIView(APIView):
    def get(self,request,*args,**kwargs):
        doctors=DoctorProfile.objects.all()
        serializer_instance=DoctorProfileSerializer(doctors,many=True)
        return Response(serializer_instance.data)
    
class DoctorDeleteAPIView(APIView):
    permission_classes=[IsAuthenticated]

    def delete(self,request,*args,**kwargs):
        if request.user.role!="admin":
            return Response({"error":"Admin only"})
        
        doctor=DoctorProfile.objects.get(id=id)
        doctor.user.delete()

        return Response({"message":"Doctor deleted"})

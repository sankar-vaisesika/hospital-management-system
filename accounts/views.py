from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from accounts.serializers import UserSerializer
from doctors.models import DoctorProfile
from patients.models import PatientProfile
# Create your views here.

class UserRegistrationAPIView(APIView):
    """
    Handles registration for Admin/Doctor/Patient
    Handles logic for profiles

    doctor registration: {
                        "username": "drjohn",
                        "password": "test123",
                        "role": "doctor",
                        "department": "Cardiology",
                        "experience": 8,
                        "consultation_fee": 700,
                        "specialist_in": "Heart Surgery"
                        }
    patient registration:{
                        "username": "patient1",
                        "password": "test123",
                        "role": "patient",
                        "gender": "Male",
                        "age": 30
                        }

    """
    def post(self,request,*args,**kwargs):
        #initialize serializer with incoming data
        serializer_instance=UserSerializer(data=request.data)
        if serializer_instance.is_valid():
            #assign the instance with a user object
            user=serializer_instance.save()
            #explicit profile creation based on role
            if user.role=="doctor":
                DoctorProfile.objects.create(user=user,
                                            department=request.data.get("department"),
                                            experience=request.data.get("experience"),
                                            consultation_fee=request.data.get("consultation_fee"),
                                            specialist_in=request.data.get("specialist_in")
                                            )
                
            elif user.role=="patient":
                PatientProfile.objects.create(user=user,
                                              gender=request.data.get("gender"),
                                              age=request.data.get("age")
                                              )
                
            return Response(serializer_instance.data, status=status.HTTP_201_CREATED)
            
    
        return Response(serializer_instance.errors, status=status.HTTP_400_BAD_REQUEST)



    

            

from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from subscription.models import Subscription
from subscription.serializers import SubscriptionSerializer,SubscriptionCreateSerializer
from datetime import date,timedelta
# Create your views here.

class SubscribeAPIView(APIView):
    '''
    Handles new subscription for patients

    Example Request:
    POST /api/subscription/subscribe/
    {
        "plan":"standard"
    }
    Example Response (201):
    {
        "id": 1,
        "plan": "standard",
        "start_date": "2026-01-20",
        "end_date": "2026-04-20",
        "is_active": true
    }
    """
    '''
    permission_classes=[IsAuthenticated]
    def post(self,request,*args,**kwargs):
        if request.user.role!="patient":
            return Response({"error":"Only patient can subscribe"},status=status.HTTP_403_FORBIDDEN)
        
        serializer_instance=SubscriptionCreateSerializer(data=request.data)
        if serializer_instance.is_valid():
            patient=request.user.patient_profile
            plan=serializer_instance.validated_data["plan"]

            if Subscription.objects.filter(patient=patient,is_active=True).exists():
                return Response({"error":"An active subscription already present in this account"},status=status.HTTP_400_BAD_REQUEST)
            
            plan_duration={
                "basic":30,
                "standard":90,
                "premium":180,
            }
            start_date=date.today()
            end_date=start_date+timedelta(days=plan_duration.get(plan,30)) #plan: The plan name sent from the frontend (e.g., "premium").get(..., 30): It looks for "premium" in your plan_duration dictionary.The "30" (Default Value): This is crucial for 2026 stability. If the frontend accidentally sends an invalid plan name (like "ultra"), the code won't crash; it will simply default to a 30-day duration.
            #or end_date = start_date + timedelta(days=plan_duration[plan])

            subscription=Subscription.objects.create(
                patient=patient,
                plan=plan,
                start_date=start_date,
                end_date=end_date,
                is_active=True
            )
            
            return Response(SubscriptionSerializer(subscription).data,status=status.HTTP_201_CREATED)
        
        return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)
    
class MySubscriptionAPIView(APIView):
    """
    Retrieves the current plan for logged-in patient
    
    Example Response(200):
    {
        "plan": "premium",
        "end_date": "2026-07-20",
        "is_active": true
    }
    """
    permission_classes=[IsAuthenticated]

    def get(self,request,*args,**kwargs):
        if request.user.role!="patient":
            return Response({"error":"Access denied"},status=status.HTTP_403_FORBIDDEN)
        
        subscription=Subscription.objects.filter(
            patient=request.user.patient_profile,
            is_active=True
        ).first()
        if not subscription:
            return Response({'message':"no active subscription"})
        serializer_instance=SubscriptionSerializer(subscription)
        return Response(serializer_instance.data)

class SubscriptionListAPIView(APIView):
    """
    Admin-only view to monitor all subscriptions across the platform.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        # RBAC: Only administrators can view the global list
        if request.user.role != "admin":
            return Response({"error": "Access denied. Admin privileges required."}, status=status.HTTP_403_FORBIDDEN)
        
        # Retrieve all records from the database
        subscriptions = Subscription.objects.all()
        # many=True is required for QuerySets (lists)
        serializer_instance = SubscriptionSerializer(subscriptions, many=True)
        return Response(serializer_instance.data)

from rest_framework import serializers
from subscription.models import Subscription

class SubscriptionSerializer(serializers.ModelSerializer):
    patient=serializers.StringRelatedField(read_only=True)

    class Meta: 
        model=Subscription
        fields="__all__"
    
class SubscriptionCreateSerializer(serializers.Serializer):
    """
    Serializer for creating a new subscription.
    Only requires the plan; start and end dates are calculated in the View.
    """   
    plan=serializers.ChoiceField(choices=['basic','standard','premium'])
    
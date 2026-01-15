from rest_framework import serializers
from subscription.models import Subscription

class SubscriptionSerializer(serializers.ModelSerializer):
    patient=serializers.StringRelatedField(write_only=True)

    class Meta: 
        model=Subscription
        fields="__all__"
    
class SubscriptionCreateSerializer(serializers.Serializer):
    plan=serializers.ChoiceField(choices=['basic','standard','premium'])
    
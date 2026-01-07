from rest_framework import serializers
from accounts.models import User

class UserSerializer(serializers.ModelSerializer):
    """
    serializer to handle User registration
    """

    #write_only ensures the password is never returned in API responses
    password=serializers.CharField(write_only=True)

    class Meta:
        model=User
        #define fields to be exposed via responses
        fields=["id","username","password","role"]

    def create(self, validated_data):
        """
        Overrides the default create method to handle password hashing
        validated_data contains the cleaned data from request
        """
        password=validated_data.pop("password") #remove password from validated data to handle it separately
        user=User(**validated_data)     #create a user instance without password
        user.set_password(password)     #set_password handle the password hashing
        user.save()                     #save the user object to the database
        return user
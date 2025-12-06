
from rest_framework import serializers
from .models import CustomUser

class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model=CustomUser
        fields=['username','password','Email']


    def create(self, validated_data):
        return super().create(validated_data)
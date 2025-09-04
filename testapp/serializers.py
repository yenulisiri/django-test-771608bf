from rest_framework import serializers
from .models import Calculation
from django.contrib.auth.models import User


class CalculationSerializer(serializers.ModelSerializer):
    """
    Serializer for the Calculation model.
    """
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), default=serializers.CurrentUserDefault())

    class Meta:
        model = Calculation
        fields = ['id', 'first_number', 'second_number', 'operation', 'result', 'user']
        read_only_fields = ['id', 'result']

    def validate(self, data):
        """
        Validate the input data.
        """
        if data['operation'] == 'divide' and data['second_number'] == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")
        return data

    def create(self, validated_data):
        """
        Override the create method to perform the calculation and save the result.
        """
        try:
            return Calculation.objects.create(**validated_data)
        except ValueError as e:
            raise serializers.ValidationError(str(e))


class UserSerializer(serializers.ModelSerializer):
    """
    Serializer for the User model.
    """
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
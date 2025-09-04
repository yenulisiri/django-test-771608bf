from rest_framework import generics
from rest_framework import permissions
from rest_framework.exceptions import ValidationError

from .models import Calculation
from .serializers import CalculationSerializer, UserSerializer
from django.contrib.auth.models import User


class CalculationListCreateAPIView(generics.ListCreateAPIView):
    """
    API view to list all calculations or create a new calculation.
    """
    queryset = Calculation.objects.all()
    serializer_class = CalculationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        try:
            serializer.save(user=self.request.user)
        except ValueError as e:
            raise ValidationError(str(e))


class CalculationRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    API view to retrieve, update, or delete a specific calculation.
    """
    queryset = Calculation.objects.all()
    serializer_class = CalculationSerializer
    permission_classes = [permissions.IsAuthenticated]


class UserListAPIView(generics.ListAPIView):
    """
    API view to list all users.  For testing and demonstration purposes only.
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAdminUser] # Ensure only admin can access user list


class UserDetailAPIView(generics.RetrieveAPIView):
    """
    API view to retrieve a specific user.  For testing and demonstration purposes only.
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAdminUser] # Ensure only admin can access user list
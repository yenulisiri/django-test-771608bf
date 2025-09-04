from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer, UserSerializer


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        data = {
            'first_number': 5,
            'second_number': 3,
            'operation': 'add',
            'user': self.user.id
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.first_number, 5)
        self.assertEqual(calculation.second_number, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8)
        self.assertEqual(calculation.user, self.user)

    def test_serializer_invalid_data(self):
        data = {
            'first_number': 5,
            'second_number': 0,
            'operation': 'divide',
            'user': self.user.id
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

        data = {
            'first_number': -5,
            'second_number': 3,
            'operation': 'add',
            'user': self.user.id
        }


        data = {
            'first_number': 5,
            'second_number': 3,
            'operation': 'invalid',
            'user': self.user.id
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operation', serializer.errors)

    def test_user_serializer(self):
        user = self.user
        serializer = UserSerializer(user)
        self.assertEqual(serializer.data['username'], user.username)
        self.assertEqual(serializer.data['email'], user.email)
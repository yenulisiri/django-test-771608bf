from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation


class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_model_creation(self):
        calculation = Calculation.objects.create(
            first_number=5,
            second_number=3,
            operation='add',
            user=self.user
        )
        self.assertEqual(calculation.first_number, 5)
        self.assertEqual(calculation.second_number, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8)
        self.assertEqual(calculation.user, self.user)
        self.assertIsNotNone(calculation.created_at)

    def test_model_validation(self):
        with self.assertRaises(ValidationError):
            Calculation.objects.create(
                first_number=-5,  # Invalid: Negative number
                second_number=3,
                operation='add',
                user=self.user
            )

        with self.assertRaises(ValueError) as context:  #Test division by zero on save
            calculation = Calculation(
                first_number=10,
                second_number=0,
                operation='divide',
                user=self.user
            )
            calculation.save() #Manually call save to trigger calculation logic

    def test_model_methods(self):
        calculation = Calculation.objects.create(
            first_number=5,
            second_number=3,
            operation='add',
            user=self.user
        )
        self.assertEqual(str(calculation), "5.0000000000 add 3.0000000000 = 8.0000000000")

        calculation = Calculation.objects.create(
            first_number=5,
            second_number=3,
            operation='subtract',
            user=self.user
        )
        self.assertEqual(calculation.result, 2)

        calculation = Calculation.objects.create(
            first_number=5,
            second_number=3,
            operation='multiply',
            user=self.user
        )
        self.assertEqual(calculation.result, 15)

        calculation = Calculation.objects.create(
            first_number=6,
            second_number=3,
            operation='divide',
            user=self.user
        )
        self.assertEqual(calculation.result, 2)

        with self.assertRaises(ValueError):
            calculation = Calculation(
                first_number=6,
                second_number=0,
                operation='divide',
                user=self.user
            )
            calculation.save()
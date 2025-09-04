from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)  # Authenticate the user

    def test_get_endpoint(self):
        url = reverse('calculation-list-create')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        url = reverse('user-list')
        self.client.force_authenticate(user=self.user) #Authenticate the admin user
        self.user.is_staff = True
        self.user.is_superuser = True
        self.user.save()

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        calculation = Calculation.objects.create(first_number=5, second_number=3, operation='add', user=self.user)
        url = reverse('calculation-retrieve-update-destroy', kwargs={'pk': calculation.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_post_endpoint(self):
        url = reverse('calculation-list-create')
        data = {
            'first_number': 5,
            'second_number': 3,
            'operation': 'add'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.first_number, 5)
        self.assertEqual(calculation.second_number, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8)
        self.assertEqual(calculation.user, self.user)

        data = {
            'first_number': 5,
            'second_number': 0,
            'operation': 'divide'
        }
        url = reverse('calculation-list-create')
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        data = {
            'first_number': -5,
            'second_number': 3,
            'operation': 'add'
        }
        url = reverse('calculation-list-create')
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_put_patch_delete_endpoints(self):
        calculation = Calculation.objects.create(first_number=5, second_number=3, operation='add', user=self.user)
        url = reverse('calculation-retrieve-update-destroy', kwargs={'pk': calculation.pk})

        data = {
            'first_number': 10,
            'second_number': 2,
            'operation': 'multiply',
            'user': self.user.id
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        calculation.refresh_from_db()
        self.assertEqual(calculation.first_number, 10)
        self.assertEqual(calculation.second_number, 2)
        self.assertEqual(calculation.operation, 'multiply')
        self.assertEqual(calculation.result, 20)

        data = {
            'first_number': 15,
        }
        response = self.client.patch(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        calculation.refresh_from_db()
        self.assertEqual(calculation.first_number, 15)

        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)
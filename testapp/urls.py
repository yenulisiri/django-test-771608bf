from django.urls import path
from . import views

urlpatterns = [
    path('calculations/', views.CalculationListCreateAPIView.as_view(), name='calculation-list-create'),
    path('calculations/<int:pk>/', views.CalculationRetrieveUpdateDestroyAPIView.as_view(), name='calculation-retrieve-update-destroy'),
    path('users/', views.UserListAPIView.as_view(), name='user-list'),
    path('users/<int:pk>/', views.UserDetailAPIView.as_view(), name='user-detail'),

]
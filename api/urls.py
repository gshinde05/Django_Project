from django.urls import path
from .views import (
    ClientListCreateAPIView, ClientRetrieveUpdateDestroyAPIView,
    ProjectCreateForClientAPIView, MyProjectsListAPIView
)

urlpatterns = [
    # Clients
    path('clients/', ClientListCreateAPIView.as_view(), name='client-list-create'),
    path('clients/<int:pk>/', ClientRetrieveUpdateDestroyAPIView.as_view(), name='client-detail'),
    path('clients/<int:client_id>/projects/', ProjectCreateForClientAPIView.as_view(), name='client-project-create'),

    # Projects assigned to logged-in user
    path('projects/', MyProjectsListAPIView.as_view(), name='my-projects'),
]

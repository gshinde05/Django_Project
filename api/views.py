from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Client, Project
from .serializers import (
    ClientListSerializer, ClientDetailSerializer,
    ProjectSerializer, ProjectCreateSerializer
)

class ClientListCreateAPIView(generics.ListCreateAPIView):
    queryset = Client.objects.all().order_by('id')
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        return ClientListSerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class ClientRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Client.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        # Return detailed view with nested projects
        if self.request.method in ('GET',):
            return ClientDetailSerializer
        return ClientListSerializer


class ProjectCreateForClientAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, client_id):
        client = get_object_or_404(Client, pk=client_id)
        serializer = ProjectCreateSerializer(data=request.data)
        if serializer.is_valid():
            project = serializer.save(client=client, created_by=request.user)
            return Response(ProjectSerializer(project).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MyProjectsListAPIView(generics.ListAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(users=self.request.user).order_by('id')

from django.db import models
from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, permissions
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status

from django.shortcuts import get_object_or_404

from .models import Contact
from .serializers import ContactSerializer, ContactDetailSerializer


class ContactViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les message envoyés via le formulaire de contact.
    """

    queryset = Contact.objects.all().order_by('-sent_at', '-id')
    serializer_class = ContactSerializer

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]
    search_fields = ['message']
    ordering_fields = ['id', 'email', 'sent_at']

    def get_permissions(self):
        """
        Instancie et renvoie la liste des permissions requises
        selon l'action du ViewSet.
        """
        if self.action in ['list', 'retrieve', 'destroy']:
            #permission_classes = [permissions.IsAdminUser]
            permission_classes = [permissions.AllowAny]
        elif self.action == 'create':
            permission_classes = [permissions.AllowAny]
        else:
            permission_classes = []
        return [permission() for permission in permission_classes]








    

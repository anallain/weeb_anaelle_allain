from rest_framework.decorators import api_view
from django.db import models
from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import viewsets, permissions, status, generics

from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.permissions import IsAuthenticated, IsAdminUser, IsAuthenticatedOrReadOnly

#from .serializers import PasswordResetRequestSerializer, PasswordResetConfirmSerializer, MyTokenObtainPairSerializer, UserListSerializer
from .serializers import UserListSerializer


User = get_user_model() 


class UserListViewSet(viewsets.ModelViewSet):
    """
    Vue pour afficher la liste des utilisateurs avec leur id, email, prénom et nom de famille.
    """
    queryset = User.objects.all()
    serializer_class = UserListSerializer
    #permission_classes = [IsAdminUser]

    def get_permissions(self):
        """
        Instancie et renvoie la liste des permissions requises
        selon l'action du ViewSet.
        """
        if self.action in ['list', 'retrieve']:
            permission_classes = [permissions.AllowAny]
        elif self.action == 'create':
            permission_classes = [permissions.AllowAny]
        elif self.action == 'destroy':
            permission_classes = [permissions.IsAdminUser]
        elif self.action in ['put', 'patch']:
            permission_classes = [permissions.IsAdminUser]
        else:
            permission_classes = [permissions.IsAdminUser]
        return [permission() for permission in permission_classes]




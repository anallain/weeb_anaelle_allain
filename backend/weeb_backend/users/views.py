from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status, generics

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


# Bonne pratique pour récupérer le modèle défini dans settings.AUTH_USER_MODEL
User = get_user_model() 


class UserListView(generics.ListAPIView):
    """
    Vue pour afficher la liste des utilisateurs avec leur id, email, prénoàm et nom de famille.
    """
    queryset = User.objects.all()
    serializer_class = UserListSerializer
    #permission_classes = [IsAdminUser]






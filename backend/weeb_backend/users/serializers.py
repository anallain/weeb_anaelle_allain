from rest_framework import serializers
from .models import CustomUser
import re


class UserListSerializer(serializers.ModelSerializer):
    """
    Serializer de la liste des utilisateurs. Seuls les administrateurs ont accès à cette liste.
    """

    class Meta:
        model = CustomUser
        #fields = ['id', 'email', 'first_name', 'last_name', 'is_active', 'is_staff']
        #read_only_fields = ['id', 'is_staff', 'is_active']
        fields = ['id', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']





















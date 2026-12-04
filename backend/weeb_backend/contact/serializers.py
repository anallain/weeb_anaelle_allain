from rest_framework import serializers
from .models import Contact
import re


class ContactSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour convertir les objets Contact en JSON.
    """
    class Meta:
        model = Contact
        fields = ['id', 'last_name', 'first_name', 'message', 'sent_at']
        read_only_fields = ['id', 'last_name', 'first_name', 'message', 'sent_at']


class ContactDetailSerializer(serializers.ModelSerializer):
    """
    Serializer détaillé pour un message envoyé via le formulaire de contact.
    """

    class Meta:
        model = Contact
        fields = [
            'id', 'last_name', 'first_name', 'message', 'sent_at',
        ]
        read_only_fields = [
            'id', 'last_name', 'first_name', 'message', 'sent_at',
        ]
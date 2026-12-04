from rest_framework import serializers
from .models import Article
import re


class ArticleSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour convertir les objets Article en JSON.
    """
    class Meta:
        model = Article
        fields =['id', 'title', 'author', 'content','is_published', 'created_at']  # Champs à inclure dans le JSON
        read_only_fields = ["id", "created_at"]     # Non modifiable avec PUT ou PATCH

    def validate_title(self, value):
        """
        Vérifie que le titre comporte au moins 5 caractères utiles
        et supprime les espaces inutiles au début et à la fin.
        """
        cleaned_value = value.strip()   # enlève les espaces
        if len(cleaned_value) < 5:
            raise serializers.ValidationError(
                "Le titre doit contenir au moins 5 caractères."
            )
        return cleaned_value



class ArticleListSerializer(serializers.ModelSerializer):
    """
    Serializer léger pour la liste des articles.
    """

    class Meta:
        model = Article
        fields = [
            'id', 'title', 'author', 'created_at',
        ]


class ArticleDetailSerializer(serializers.ModelSerializer):
    """
    Serializer détaillé pour un article.
    """

    class Meta:
        model = Article
        fields = [
            'id', 'title', 'content', 'author', 'created_at',
        ]
        read_only_fields = [
            'id', 'author', 'created_at',
        ]
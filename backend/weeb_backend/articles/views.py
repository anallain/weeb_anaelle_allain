from django.db import models
from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, permissions
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status

from django.shortcuts import get_object_or_404

from .models import Article
from .serializers import ArticleSerializer, ArticleDetailSerializer
from .permissions import IsAuthorOrReadOnly, IsAdminOrIsAuthorOrReadOnly


class ArticleViewSet(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les articles.
    """

    queryset = Article.objects.all().order_by('-created_at', '-id')
    serializer_class = ArticleSerializer

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]
    search_fields = ['title', 'content']
    ordering_fields = ['id', 'title', 'created_at', 'author']

    def perform_create(self, serializer):
        """
        Assigne automatiquement l'utilisateur connecté comme auteur.
        """
        serializer.save(author=self.request.user)

    def perform_update(self, serializer):
        """
        Hook appelé lors d'un PUT ou PATCH.

        Ici, on laisse le serializer sauvegarder normalement.
        On pourrait ajouter ici une logique métier :
        - log d'audit ;
        - notification ;
        - mise à jour d'un champ spécifique ;
        - vérification supplémentaire.
        """
        serializer.save()


    def get_permissions(self):
        """
        Instancie et renvoie la liste des permissions requises
        selon l'action du ViewSet.
        """
        if self.action in ['list', 'retrieve']:
            permission_classes = [permissions.AllowAny]
        elif self.action == 'create':
            permission_classes = [permissions.IsAuthenticated]
        elif self.action == 'destroy':
            permission_classes = [IsAdminOrIsAuthorOrReadOnly]
        elif self.action in ['put', 'patch']:
            permission_classes = [IsAuthorOrReadOnly]
        else:
            permission_classes = [permissions.IsAdminUser]
        return [permission() for permission in permission_classes]


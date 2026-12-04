from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Autorise la lecture à tout le monde,
    mais limite les modifications à l'auteur de l'article.
    """
    message = "Vous devez être l'auteur de cet article pour le modifier."
    def has_object_permission(self, request, view, obj):
        """
        Vérifie les permissions sur un objet précis.
        """
        # SAFE_METHODS contient GET, HEAD et OPTIONS.
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.author == request.user


class IsAdminOrIsAuthorOrReadOnly(permissions.BasePermission):
    """
    Autorise la lecture à tout le monde,
    mais limite la suppression aux administrateurs et au proprietaire.
    """
    message = "Vous devez être administrateur ou l'auteur de l'article pour le supprimer."
    def has_object_permission(self, request, view, obj):
        """
        Vérifie les permissions sur un objet précis.
        """
        if request.method in permissions.SAFE_METHODS:
            return True
        elif obj.author == request.user:
            return True
        elif request.user.is_staff == True:
            return True
        return False


    

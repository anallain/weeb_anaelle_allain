from django.db import models
from django.conf import settings

class Article(models.Model):
    """
    Modèle pour représenter un article de blog.
    """
    title = models.CharField(max_length=255, unique=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

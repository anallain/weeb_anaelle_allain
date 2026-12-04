from django.db import models

class Article(models.Model):
    """
    Modèle pour représenter un article de blog.
    """
    title = models.CharField(max_length=255, unique=True)
    author = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.id

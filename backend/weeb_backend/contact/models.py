from django.db import models

class Contact(models.Model):
    """
    Modèle pour représenter les données obtenues via le formulaire de contact.
    """
    last_name = models.CharField(max_length=255, blank=False)
    first_name = models.CharField(max_length=255, blank=False)
    email = models.EmailField(blank=False)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.id

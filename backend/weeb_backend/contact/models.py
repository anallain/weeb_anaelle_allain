from django.db import models

class Contact(models.Model):
    """
    Modèle pour représenter les données obtenues via le formulaire de contact.
    """
    last_name = models.CharField(max_length=50, blank=False, null=False)
    first_name = models.CharField(max_length=50, blank=False, null=False)
    email = models.EmailField(blank=False, null=False)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    REQUIRED_FIELDS = [last_name, first_name, email, message]


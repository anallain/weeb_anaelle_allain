from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.base_user import BaseUserManager # Nouvel import
from django.utils.translation import gettext_lazy as _

# --- 1. LE MANAGER ---
class CustomUserManager(BaseUserManager):
    """
    Gestionnaire personnalisé où l'email est l'identifiant unique
    pour l'authentification, à la place du nom d'utilisateur.
    """
    def create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError(_("L'adresse email doit être renseignée."))
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password) # Hache le mot de passe de façon sécurisée
        user.save()
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError(_('Le SuperUtilisateur doit avoir is_staff=True.'))
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(_('Le SuperUtilisateur doit avoir is_superuser=True.'))

        return self.create_user(email, password, **extra_fields)

# --- 2. LE MODÈLE USER ---
class CustomUser(AbstractUser):
    username = None

    first_name = models.CharField(max_length=50, blank=False, null=False)
    last_name = models.CharField(max_length=50, blank=False, null=False)
    #is_active = models.BinaryField(default=0, blank=False)
    is_active = models.BooleanField(default=False, blank=False)

    email = models.EmailField(_('adresse email'), unique=True, blank=False)
    USERNAME_FIELD = 'email'

    REQUIRED_FIELDS = [first_name, last_name]

    objects = CustomUserManager()

    def __str__(self):
        return self.email

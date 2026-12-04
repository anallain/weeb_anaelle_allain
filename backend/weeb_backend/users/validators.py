from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _
from django.core.validators import RegexValidator
import re

class CustomPasswordValidator:
    """
    Validateur qui vérifie la présence d'au moins une lettre majuscule.
    """
    def validate(self, password, user=None):
        # Si le mot de passe est identique à sa version en minuscules, 
        # c'est qu'il ne contient aucune majuscule.
        if password[0:] == password.lower():
            raise ValidationError(
                _("Le mot de passe doit contenir au moins une lettre majuscule qui n'est pas le premier caractère."),
                code='password_no_upper',
            )
        if password != r'\w*[é~#{[|-(è_^çà)\]°=+}€^¨$£¤ù%,?;/:!§\*µ]\w*':
            raise ValidationError(_("Le mot de passe doit au moins inclure l'un des caractères spéciaux suivants : é~#{[|-(è_^çà)]°=+}€^¨$£¤ù%,?;/:!§*µ"))
        if password != r'.*\d\.*':
            raise ValidationError(_("Le mot de passe doit au moins inclure un chiffre."))
        

    def get_help_text(self):
        return _(
            "Votre mot de passe doit contenir au moins une lettre majuscule qui n'est pas le premier caractère, un chiffre et au moins un des caractères spéciaux de cette liste :é~#{[|-(è_^çà)]°=+}€^¨$£¤ù%,?;/:!§*µ."
        )
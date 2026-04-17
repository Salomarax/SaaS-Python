from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import CharField
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    """
    Default custom user model for Req Saas.
    """

    name = CharField(_("Name of User"), blank=True, max_length=255)

    first_name = None
    last_name = None

    empresa = models.ForeignKey(
        "requisitos.Empresa",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="usuarios",
    )

    ROL_CHOICES = [
        ("editor", "Editor"),
        ("viewer", "Viewer"),
    ]

    rol = models.CharField(
        max_length=10,
        choices=ROL_CHOICES,
        default="viewer",
    )



    def __str__(self):
        return self.username

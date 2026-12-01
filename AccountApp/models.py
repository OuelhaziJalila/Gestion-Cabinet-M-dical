
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import (
    MinLengthValidator,
    RegexValidator,
)
from django.core.exceptions import ValidationError
from django.utils import timezone


# Validateur du numéro de téléphone : exactement 8 chiffres
phone_validator = RegexValidator(
    regex=r'^\d{8}$',
    message="Le numéro de téléphone doit contenir exactement 8 chiffres."
)

# Validateur du numéro CIN : exactement 8 chiffres
national_id_validator = RegexValidator(
    regex=r'^\d{8}$',
    message="Le numéro CIN doit contenir exactement 8 chiffres."
)


# Validateur de la date de naissance
def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError(
            "La date de naissance doit être antérieure à aujourd'hui."
        )


# Modèle utilisateur personnalisé
class User(AbstractUser):
    pass


# Modèle Specialty
class Specialty(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name = "Spécialité"
        verbose_name_plural = "Spécialités"
        ordering = ['name']

    def __str__(self):
        return self.name


# Modèle Doctor
class Doctor(User):
    license_number = models.CharField(
        "Numéro d'inscription à l'ordre",
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)]
    )

    phone = models.CharField(
        "Numéro de téléphone",
        max_length=8,
        validators=[phone_validator]
    )

    specialties = models.ManyToManyField(
        Specialty,
        related_name='doctors'
    )

    class Meta:
        verbose_name = "Médecin"
        verbose_name_plural = "Médecins"
        ordering = ['last_name']

    def __str__(self):
        return f"Dr {self.first_name} {self.last_name}"


# Modèle Patient
class Patient(User):
    national_id = models.CharField(
        "Numéro CIN",
        max_length=8,
        unique=True,
        validators=[national_id_validator]
    )

    phone = models.CharField(
        "Numéro de téléphone",
        max_length=8,
        validators=[phone_validator]
    )

    birth_date = models.DateField(
        "Date de naissance",
        validators=[validate_past_date]
    )

    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"
        ordering = ['last_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

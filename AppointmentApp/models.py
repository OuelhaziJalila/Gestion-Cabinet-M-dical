
from django.db import models
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError
from django.utils import timezone


# Les différents statuts d'un rendez-vous
class Status(models.TextChoices):
    PENDING = 'PENDING', 'En attente'
    CONFIRMED = 'CONFIRMED', 'Confirmé'
    CANCELLED = 'CANCELLED', 'Annulé'


class Appointment(models.Model):

    reason = models.TextField()

    prescription = models.FileField(
        blank=True,
        upload_to='prescriptions/',
        validators=[
            FileExtensionValidator(allowed_extensions=['pdf'])
        ]
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    duration_minutes = models.PositiveIntegerField(default=30)

    appointment_date = models.DateTimeField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    patient = models.ForeignKey(
        'AccountApp.Patient',
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    doctor = models.ForeignKey(
        'AccountApp.Doctor',
        on_delete=models.CASCADE,
        related_name='appointments'
    )

    # Validation de la date du rendez-vous
    def clean(self):
        super().clean()

        if not self.appointment_date:
            return

        date_changed = True

        if self.pk:
            old_appointment = Appointment.objects.filter(
                pk=self.pk
            ).first()

            if old_appointment:
                date_changed = (
                    old_appointment.appointment_date
                    != self.appointment_date
                )

        if date_changed and self.appointment_date <= timezone.now():
            raise ValidationError({
                'appointment_date':
                "La date du rendez-vous doit être dans le futur."
            })

    class Meta:
        verbose_name = "Rendez-vous"
        verbose_name_plural = "Rendez-vous"

        ordering = ['appointment_date']

        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment_date'
            )
        ]

    # Affichage lisible d'un rendez-vous
    def __str__(self):
        return (
            f"{self.patient} - {self.doctor} "
            f"- {self.appointment_date}"
        )

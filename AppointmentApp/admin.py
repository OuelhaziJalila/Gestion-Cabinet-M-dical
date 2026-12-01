
from django.contrib import admin
from django.utils import timezone
from datetime import timedelta

from .models import Appointment


# Filtre personnalisé selon la date du rendez-vous
class AppointmentDateFilter(admin.SimpleListFilter):

    title = "Date du rendez-vous"

    parameter_name = "appointment_date"

    def lookups(self, request, model_admin):
        return [
            ('today', "Aujourd'hui"),
            ('week', "Cette semaine"),
            ('upcoming', "À venir"),
        ]

    def queryset(self, request, queryset):

        today = timezone.localdate()

        if self.value() == 'today':
            return queryset.filter(
                appointment_date__date=today
            )

        elif self.value() == 'week':
            start_week = today - timedelta(days=today.weekday())
            end_week = start_week + timedelta(days=7)

            return queryset.filter(
                appointment_date__date__gte=start_week,
                appointment_date__date__lt=end_week
            )

        elif self.value() == 'upcoming':
            return queryset.filter(
                appointment_date__gt=timezone.now()
            )


# Inline pour afficher les rendez-vous dans la fiche Patient
class AppointmentInline(admin.StackedInline):

    model = Appointment

    extra = 0

    fields = (
        'doctor',
        'appointment_date',
        'duration_minutes',
        'status',
        'reason',
        'prescription',
    )


# Actions de confirmation et d'annulation
@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirm_appointments(modeladmin, request, queryset):

    queryset.update(status='CONFIRMED')


@admin.action(description="Annuler les rendez-vous sélectionnés")
def cancel_appointments(modeladmin, request, queryset):

    queryset.update(status='CANCELLED')


# Administration des rendez-vous
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'appointment_date',
        'doctor',
        'patient',
        'duration_minutes',
        'status',
    )

    list_filter = (
        'status',
        'doctor',
        AppointmentDateFilter,
    )

    search_fields = (
        'patient__last_name',
        'patient__national_id',
        'doctor__last_name',
        'doctor__license_number',
    )

    ordering = ('-appointment_date',)

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    fieldsets = (
        ("Participants", {
            'fields': ('doctor', 'patient')
        }),

        ("Planification", {
            'fields': (
                'appointment_date',
                'duration_minutes',
                'status',
            )
        }),

        ("Dossier", {
            'fields': (
                'reason',
                'prescription',
            )
        }),

        ("Suivi", {
            'fields': (
                'created_at',
                'updated_at',
            )
        }),
    )

    actions = [
        confirm_appointments,
        cancel_appointments,
    ]

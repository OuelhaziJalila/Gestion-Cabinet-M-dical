
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, Doctor, Patient, Specialty
from AppointmentApp.admin import AppointmentInline


# Administration de Specialty
@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):

    list_display = ('name',)

    search_fields = ('name',)

    ordering = ('name',)


# Administration de Doctor
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):

    list_display = (
        'last_name',
        'first_name',
        'license_number',
        'phone',
    )

    list_filter = ('specialties',)

    search_fields = (
        'license_number',
        'last_name',
        'first_name',
    )

    ordering = ('last_name',)

    filter_horizontal = ('specialties',)

    fieldsets = (
        ("Compte", {
            'fields': (
                'username',
                'email',
                'first_name',
                'last_name',
            )
        }),

        ("Médecin", {
            'fields': (
                'license_number',
                'phone',
                'specialties',
            )
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ('license_number',)
        return ()


# Administration de Patient
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):

    list_display = (
        'last_name',
        'first_name',
        'national_id',
        'phone',
        'birth_date',
    )

    search_fields = (
        'last_name',
        'first_name',
        'national_id',
    )

    ordering = ('last_name',)

    inlines = [AppointmentInline]

    fieldsets = (
        ("Compte", {
            'fields': (
                'username',
                'email',
                'first_name',
                'last_name',
            )
        }),

        ("Patient", {
            'fields': (
                'national_id',
                'phone',
                'birth_date',
            )
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        if obj:
            return ('national_id',)
        return ()


# Administration du modèle User
@admin.register(User)
class CustomUserAdmin(UserAdmin):

    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {
            'fields': (
                'first_name',
                'last_name',
                'email',
            )
        }),
    )

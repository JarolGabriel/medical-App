from django.contrib import admin

from .models import Insurance, MedicalRecord, Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ["first_name", "last_name", "email", "date_of_birth"]
    search_fields = ["first_name", "last_name", "email"]


@admin.register(Insurance)
class InsuranceAdmin(admin.ModelAdmin):
    list_display = ["patient", "provider", "policy_number", "expiration_date"]


@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ["patient", "date", "diagnosis"]
    list_filter = ["date"]

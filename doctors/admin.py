from django.contrib import admin

from .models import Department, Doctor, DoctorAvailability, MedicalNote


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ["name", "description"]
    search_fields = ["name"]


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ["first_name", "last_name", "qualification", "department", "email"]
    list_filter = ["department"]
    search_fields = ["first_name", "last_name", "email"]

    fieldsets = (
        (
            "Personal Information",
            {
                "fields": (
                    "first_name",
                    "last_name",
                    "email",
                    "contact_number",
                    "address",
                    "is_on_vacation",
                )
            },
        ),
        (
            "Professional Information",
            {"fields": ("qualification", "department", "biography", "hire_date")},
        ),
    )


@admin.register(DoctorAvailability)
class DoctorAvailabilityAdmin(admin.ModelAdmin):
    list_display = ["doctor", "start_date", "end_date", "start_time", "end_time"]
    list_filter = ["start_date", "doctor"]
    date_hierarchy = "start_date"


@admin.register(MedicalNote)
class MedicalNoteAdmin(admin.ModelAdmin):
    list_display = ["doctor", "patient_name", "date"]
    list_filter = ["doctor", "date"]
    search_fields = ["patient_name", "note"]
    date_hierarchy = "date"
    readonly_fields = ["date"]

    fieldsets = (
        (
            "Note Information",
            {"fields": ("doctor", "patient_name", "note")},
        ),
        (
            "Metadata",
            {
                "fields": ("date",),
                "classes": ("collapse",),  # Esto lo hace colapsable
            },
        ),
    )

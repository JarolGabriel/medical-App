from django.contrib import admin

from bookings.models import Appointment, MedicalNote


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = [
        "patient",
        "doctor",
        "appointment_date",
        "appointment_time",
        "status",
    ]
    list_filter = ["status", "appointment_date", "doctor"]
    search_fields = [
        "patient__first_name",
        "patient__last_name",
        "doctor__first_name",
        "doctor__last_name",
    ]
    date_hierarchy = "appointment_date"

    fieldsets = (
        (
            "Appointment Details",
            {"fields": ("patient", "doctor", "appointment_date", "appointment_time")},
        ),
        ("Status & Notes", {"fields": ("status", "notes")}),
    )


@admin.register(MedicalNote)
class MedicalNoteAdmin(admin.ModelAdmin):
    list_display = ["appointment", "date", "note_preview"]
    list_filter = ["date"]
    search_fields = ["note"]
    date_hierarchy = "date"

    def note_preview(self, obj):
        """Display first 50 characters of the note"""
        return obj.note[:50] + "..." if len(obj.note) > 50 else obj.note

    note_preview.short_description = "Note Preview"

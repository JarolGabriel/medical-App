from django.db import models

from doctors.models import Doctor
from patients.models import Patient


class Appointment(models.Model):
    """
    Model for medical appointments between patients and doctors.
    A patient books an appointment with a doctor.
    """

    STATUS_CHOICES = [
        ("scheduled", "Scheduled"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
        ("no_show", "No Show"),
    ]

    patient = models.ForeignKey(
        Patient, on_delete=models.CASCADE, related_name="appointments"
    )

    doctor = models.ForeignKey(
        Doctor, on_delete=models.CASCADE, related_name="appointments"
    )

    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    notes = models.TextField(blank=True, null=True)
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default="scheduled"
    )

    class Meta:
        verbose_name = "Appointment"
        verbose_name_plural = "Appointments"
        ordering = ["-appointment_date", "-appointment_time"]
        unique_together = ["doctor", "appointment_date", "appointment_time"]

    def __str__(self):
        return f"{self.patient.first_name} with Dr. {self.doctor.last_name} on {self.appointment_date}"


class MedicalNote(models.Model):
    """
    Model for medical notes created during appointments.
    An appointment can include multiple medical notes.
    """

    appointment = models.ForeignKey(
        Appointment, on_delete=models.CASCADE, related_name="medical_notes"
    )
    note = models.TextField()
    date = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Medical Note"
        verbose_name_plural = "Medical Notes"
        ordering = ["-date"]

    def __str__(self):
        return f"Note for appointment on {self.appointment.appointment_date}"

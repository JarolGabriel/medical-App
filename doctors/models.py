from django.db import models


class Department(models.Model):
    """
    Model for hospital departments.
    Examples: Cardiology, Pediatrics, Traumatology.
    """

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = "Department"
        verbose_name_plural = "Departments"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Doctor(models.Model):
    """
    Model for doctors in the system.
    A doctor belongs to one department.
    """

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    qualification = models.CharField(
        max_length=200, help_text="Ejemplo: MD, PhD, Especialista en Cardiología"
    )
    contact_number = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()
    biography = models.TextField(
        blank=True, null=True, help_text="Información profesional del doctor"
    )
    hire_date = models.DateField(
        null=True, blank=True, help_text="Fecha en que empezó a trabajar"
    )

    is_on_vacation = models.BooleanField(default=False)

    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="doctors",
    )

    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name}"

    def get_full_name(self):
        """Método auxiliar para obtener el nombre completo"""
        return f"Dr. {self.first_name} {self.last_name}"


class DoctorAvailability(models.Model):
    """
    Model for doctor availability schedules.
    A doctor can have multiple availability time ranges.
    """

    doctor = models.ForeignKey(
        Doctor, on_delete=models.CASCADE, related_name="availabilities"
    )
    start_date = models.DateField()
    end_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    class Meta:
        verbose_name = "Doctor Availability"
        verbose_name_plural = "Doctor Availabilities"
        ordering = ["start_date", "start_time"]

    def __str__(self):
        return f"{self.doctor.get_full_name()} - {self.start_date} {self.start_time} to {self.end_time}"


class MedicalNote(models.Model):
    """
    Model for medical notes written by doctors.
    """

    doctor = models.ForeignKey(
        Doctor, on_delete=models.CASCADE, related_name="medical_notes"
    )
    patient_name = models.CharField(max_length=200)
    note = models.TextField()
    date = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Medical Note"
        verbose_name_plural = "Medical Notes"
        ordering = ["-date"]

    def __str__(self):
        return f"Note by {self.doctor.get_full_name()} for {self.patient_name} - {self.date}"

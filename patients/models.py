from django.db import models


class Patient(models.Model):
    """
    This Model for storing Patient information
    """

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    contact_number = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.TextField()
    medical_history = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"


class Insurance(models.Model):
    """
    Model for patient Health Insurance
    One-to-one relationship: one patient has one insurance policy
    """

    patient = models.OneToOneField(
        Patient, on_delete=models.CASCADE, related_name="insurance"
    )
    provider = models.CharField(max_length=200)
    policy_number = models.CharField(max_length=100, unique=True)
    expiration_date = models.DateField()

    class Meta:
        verbose_name = "Insurance"
        verbose_name_plural = "Insurances"

    def __str__(self):
        return f"Insurance for {self.patient.first_name} - {self.provider}"


class MedicalRecord(models.Model):
    """
    Model for patient medical record
    One-to-one relationship: one patient has multiple records
    """

    patient = models.ForeignKey(
        Patient, on_delete=models.CASCADE, related_name="medical_records"
    )
    date = models.DateField()
    diagnosis = models.TextField()
    treatment = models.TextField()
    follow_up_date = models.DateField(blank=True, null=True)

    class Meta:
        verbose_name = "Medical Record"
        verbose_name_plural = "Medical Records"
        ordering = ["-date"]

    def __str__(self):
        return f"Record for {self.patient.first_name} on {self.date}"

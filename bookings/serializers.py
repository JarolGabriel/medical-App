from doctors.serializers import DoctorSerializer
from rest_framework import serializers

from patients.serializers import PatientSerializer

from .models import Appointment, MedicalNote


class MedicalNoteSerializer(serializers.ModelSerializer):
    """
    Serializer for MedicalNote model.
    """

    class Meta:
        model = MedicalNote
        fields = "__all__"
        read_only_fields = ["id", "date"]


class AppointmentSerializer(serializers.ModelSerializer):
    """
    Serializer for Appointment model.
    Includes nested doctor, patient, and medical notes information.
    """

    doctor_details = DoctorSerializer(source="doctor", read_only=True)
    patient_details = PatientSerializer(source="patient", read_only=True)
    medical_notes = MedicalNoteSerializer(many=True, read_only=True)

    class Meta:
        model = Appointment
        fields = [
            "id",
            "patient",
            "doctor",
            "appointment_date",
            "appointment_time",
            "notes",
            "status",
            "doctor_details",
            "patient_details",
            "medical_notes",
        ]
        read_only_fields = ["id"]

    def validate(self, data):
        """
        Validar que no haya citas duplicadas para el mismo doctor
        en la misma fecha y hora.
        """
        doctor = data.get("doctor")
        appointment_date = data.get("appointment_date")
        appointment_time = data.get("appointment_time")

        # Si estamos actualizando, excluir la cita actual
        instance_id = self.instance.id if self.instance else None

        existing = Appointment.objects.filter(
            doctor=doctor,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
        ).exclude(id=instance_id)

        if existing.exists():
            raise serializers.ValidationError(
                "Ya existe una cita para este doctor en esta fecha y hora."
            )

        return data


class AppointmentCreateSerializer(serializers.ModelSerializer):
    """
    Serializer simplificado para CREAR citas.
    No incluye relaciones anidadas para evitar payload complejo.
    """

    class Meta:
        model = Appointment
        fields = [
            "patient",
            "doctor",
            "appointment_date",
            "appointment_time",
            "notes",
            "status",
        ]

    def validate(self, data):
        """Misma validación que AppointmentSerializer"""
        doctor = data.get("doctor")
        appointment_date = data.get("appointment_date")
        appointment_time = data.get("appointment_time")

        existing = Appointment.objects.filter(
            doctor=doctor,
            appointment_date=appointment_date,
            appointment_time=appointment_time,
        )

        if existing.exists():
            raise serializers.ValidationError(
                "Ya existe una cita para este doctor en esta fecha y hora."
            )

        return data

from datetime import date

from rest_framework import serializers

from bookings.models import Appointment

from .models import Department, Doctor, DoctorAvailability, MedicalNote


class DoctorAppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ["id", "appointment_date", "appointment_time", "status"]


class DepartmentSerializer(serializers.ModelSerializer):
    """
    Serializer for Department model.
    Simple serializer with all fields.
    """

    class Meta:
        model = Department
        fields = "__all__"
        read_only_fields = ["id"]


class DoctorAvailabilitySerializer(serializers.ModelSerializer):
    """
    Serializer for DoctorAvailability model.
    """

    doctor_name = serializers.CharField(source="doctor.get_full_name", read_only=True)

    class Meta:
        model = DoctorAvailability
        fields = [
            "id",
            "doctor",
            "doctor_name",
            "start_date",
            "end_date",
            "start_time",
            "end_time",
        ]
        read_only_fields = ["id"]

    def validate(self, data):
        """
        Validación personalizada: end_date debe ser >= start_date
        """
        start_date = data.get("start_date")
        end_date = data.get("end_date")

        if end_date < start_date:
            raise serializers.ValidationError(
                "La fecha de fin no puede ser anterior a la fecha de inicio."
            )

        start_time = data.get("start_time")
        end_time = data.get("end_time")

        if end_time <= start_time:
            raise serializers.ValidationError(
                "La hora de fin debe ser posterior a la hora de inicio."
            )

        return data


class DoctorSerializer(serializers.ModelSerializer):
    """
    Serializer for Doctor model.
    Includes nested department information.
    """

    department_details = DepartmentSerializer(source="department", read_only=True)
    full_name = serializers.SerializerMethodField()
    availabilities = DoctorAvailabilitySerializer(many=True)
    appointments = DoctorAppointmentSerializer(many=True)
    experience = serializers.SerializerMethodField()

    class Meta:
        model = Doctor
        fields = [
            "id",
            "experience",
            "first_name",
            "last_name",
            "full_name",
            "qualification",
            "contact_number",
            "email",
            "address",
            "biography",
            "is_on_vacation",
            "department",
            "department_details",
            "availabilities",
            "appointments",
        ]
        read_only_fields = ["id"]

    def get_experience(self, obj):
        today = date.today()
        years_of_experience = today.year - obj.hire_date.year

        if (today.month, today.day) < (obj.hire_date.month, obj.hire_date.day):
            years_of_experience -= 1
        return max(0, years_of_experience)

    def validate_email(self, value):
        import re

        regex = r"^[^@]+@[^@]+\.[^@]+$"

        if not re.match(regex, value):
            raise serializers.ValidationError("El correo debe incluir @example.com")
        return value

    def validate(self, attrs):
        if len(attrs["contact_number"]) <= 10 and attrs["is_on_vacation"]:
            raise serializers.ValidationError(
                "por favor ingresa el numero valido antes de irte a vacaciones"
            )
        return super().validate(attrs)

    def get_full_name(self, obj):
        """
        Método para generar el campo 'full_name'.
        DRF llama automáticamente a get_<nombre_campo> para SerializerMethodField.
        """
        return f"Dr. {obj.first_name} {obj.last_name}"


class MedicalNoteSerializer(serializers.ModelSerializer):
    """
    Serializer for MedicalNote model (from doctors app).
    """

    doctor_name = serializers.CharField(source="doctor.get_full_name", read_only=True)

    class Meta:
        model = MedicalNote
        fields = [
            "id",
            "doctor",
            "doctor_name",
            "patient_name",
            "note",
            "date",
        ]
        read_only_fields = ["id", "date"]

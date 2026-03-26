import re
from datetime import date

from rest_framework import serializers

from bookings.models import Appointment

from .models import Insurance, MedicalRecord, Patient


class InsuranceSerializer(serializers.ModelSerializer):
    """
    Serializer for Insurance model.
    """

    class Meta:
        model = Insurance
        fields = "__all__"
        read_only_fields = ["id"]


class MedicalRecordSerializer(serializers.ModelSerializer):
    """
    Serializer for MedicalRecord model.
    """

    class Meta:
        model = MedicalRecord
        fields = "__all__"
        read_only_fields = ["id"]


class PatientAppointmentSerializer(serializers.ModelSerializer):
    """
    Serializer simplificado para mostrar citas dentro del paciente.
    """

    doctor = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Appointment

        fields = [
            "id",
            "appointment_date",
            "appointment_time",
            "status",
            "notes",
            "doctor",
        ]


class PatientSerializer(serializers.ModelSerializer):
    """
    Serializer for Patient model.
    Includes nested insurance and medical records.
    """

    insurance = InsuranceSerializer(read_only=True)
    medical_records = MedicalRecordSerializer(many=True, read_only=True)
    appointments = PatientAppointmentSerializer(many=True, read_only=True)
    age = serializers.SerializerMethodField()

    class Meta:
        model = Patient
        fields = "__all__"
        read_only_fields = ["id"]

    def get_age(self, obj):
        age_td = date.today() - obj.date_of_birth
        return age_td.days // 365

    def validate_email(self, value):
        email_regex = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

        if not re.match(email_regex, value):
            raise serializers.ValidationError(
                "El email debe tener un formato válido (ejemplo: usuario@dominio.com)"
            )

        # Validación extra: que no sea de dominios temporales
        dominios_bloqueados = ["tempmail.com", "throwaway.email", "10minutemail.com"]
        dominio = value.split("@")[1]

        if dominio in dominios_bloqueados:
            raise serializers.ValidationError(
                "No se permiten correos de dominios temporales"
            )

        return value

    # VALIDACIÓN 2: Número de contacto
    def validate_contact_number(self, value):
        """
        Valida que el número de contacto:
        - Solo tenga números, espacios, guiones y paréntesis
        - Tenga entre 7 y 20 caracteres (sin contar espacios)
        """
        # Remover espacios para contar caracteres reales
        numero_sin_espacios = (
            value.replace(" ", "").replace("-", "").replace("(", "").replace(")", "")
        )

        # Verificar que solo tenga dígitos después de limpiar
        if not numero_sin_espacios.isdigit():
            raise serializers.ValidationError(
                "El número de contacto solo puede contener números, espacios, guiones y paréntesis"
            )

        # Verificar longitud
        if len(numero_sin_espacios) < 7:
            raise serializers.ValidationError(
                "El número de contacto debe tener al menos 7 dígitos"
            )

        if len(numero_sin_espacios) > 20:
            raise serializers.ValidationError(
                "El número de contacto no puede tener más de 20 dígitos"
            )

        return value

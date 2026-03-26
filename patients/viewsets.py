from datetime import date, timedelta

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from patients.models import Insurance, MedicalRecord, Patient
from patients.serializers import (
    InsuranceSerializer,
    MedicalRecordSerializer,
    PatientSerializer,
)


class PatientViewSet(viewsets.ModelViewSet):
    serializer_class = PatientSerializer
    queryset = Patient.objects.all()

    @action(methods=["GET"], detail=True, url_path="medical-history")
    def medical_history_report(self, request, pk):

        patient = self.get_object()
        try:
            insurance = patient.insurance
            insurance_data = {
                "provider": insurance.provider,
                "policy_number": insurance.policy_number,
                "expiration_date": insurance.expiration_date,
            }
        except Insurance.DoesNotExist:
            insurance_data = None

        records = patient.medical_records.all()
        records_list = []

        for record in records:
            record_dict = {
                "date": record.date,
                "diagnosis": record.diagnosis,
                "treatment": record.treatment,
                "follow_up_date": record.follow_up_date,
            }

            records_list.append(record_dict)

        report = {
            "patient_info": {
                "id": patient.id,
                "contact_number": patient.contact_number,
                "email": patient.email,
                "full_name": patient.get_full_name(),
                "date_of_birth": patient.date_of_birth,
                "medical_history": patient.medical_history,
            },
            "insurance": insurance_data,
            "medical_records": records_list,
        }
        return Response(report)


class InsuranceViewSet(viewsets.ModelViewSet):
    serializer_class = InsuranceSerializer
    queryset = Insurance.objects.all()

    @action(methods=["GET"], detail=False, url_path="expiring-soon")
    def expiring_soon(self, request):
        """
        Devuelve todos los seguros que expiran en los próximos 30 días.
        """

        today = date.today()
        thirty_days_later = today + timedelta(days=30)

        expiring_insurances = Insurance.objects.filter(
            expiration_date__gte=today, expiration_date__lte=thirty_days_later
        )

        serializer = self.get_serializer(expiring_insurances, many=True)

        return Response(
            {"count": expiring_insurances.count(), "insurances": serializer.data}
        )

    @action(methods=["GET"], detail=False, url_path="expired")
    def expired(self, request):
        """
        Devuelve todos los seguros que ya expiraron.
        """
        today = date.today()

        expired_insurances = Insurance.objects.filter(expiration_date__lt=today)

        serializer = self.get_serializer(expired_insurances, many=True)

        return Response(
            {"count": expired_insurances.count(), "insurances": serializer.data}
        )

    @action(methods=["POST"], detail=True, url_path="renew")
    def renew(self, request, pk):
        """
        Renueva un seguro por un año más desde su fecha de expiración actual.
        """
        insurance = self.get_object()

        from dateutil.relativedelta import relativedelta

        insurance.expiration_date = insurance.expiration_date + relativedelta(years=1)
        insurance.save()

        serializer = self.get_serializer(insurance)

        return Response(
            {"message": "Seguro renovado exitosamente", "insurance": serializer.data}
        )


class MedicalRecordViewSet(viewsets.ModelViewSet):
    serializer_class = MedicalRecordSerializer
    queryset = MedicalRecord.objects.all()

    @action(methods=["GET"], detail=False, url_path="recent")
    def recent(self, request):
        """
        Devuelve los registros médicos de los últimos 7 días.
        """
        seven_days_ago = date.today() - timedelta(days=7)

        recent_records = MedicalRecord.objects.filter(date__gte=seven_days_ago)

        serializer = self.get_serializer(recent_records, many=True)

        return Response({"count": recent_records.count(), "records": serializer.data})

    @action(methods=["GET"], detail=False, url_path="by-patient")
    def by_patient(self, request):
        """
        Devuelve registros médicos filtrados por ID de paciente.
        Uso: /api/medical-records/by-patient/?patient_id=1
        """
        patient_id = request.query_params.get("patient_id")

        if not patient_id:
            return Response(
                {"error": "Debes proporcionar patient_id como parámetro"}, status=400
            )

        records = MedicalRecord.objects.filter(patient_id=patient_id)

        serializer = self.get_serializer(records, many=True)

        return Response(
            {
                "patient_id": patient_id,
                "count": records.count(),
                "records": serializer.data,
            }
        )

    @action(methods=["GET"], detail=False, url_path="pending-followup")
    def pending_followup(self, request):
        """
        Devuelve registros que tienen una fecha de seguimiento programada
        pero que aún no ha pasado.
        """
        today = date.today()

        pending_records = MedicalRecord.objects.filter(
            follow_up_date__isnull=False, follow_up_date__gte=today
        )

        serializer = self.get_serializer(pending_records, many=True)

        return Response({"count": pending_records.count(), "records": serializer.data})

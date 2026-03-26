from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from bookings.models import Appointment
from bookings.serializers import AppointmentSerializer
from doctors.models import Department, Doctor, DoctorAvailability, MedicalNote
from doctors.permissions import IsDoctor

from .serializers import (
    DepartmentSerializer,
    DoctorAvailabilitySerializer,
    DoctorSerializer,
    MedicalNoteSerializer,
)


class DoctorViewSet(viewsets.ModelViewSet):
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()
    permission_classes = [IsAuthenticated, IsDoctor]

    @action(["POST"], detail=True, url_path="set-on-vacation")
    def set_on_vacation(self, request, pk):
        doctor = self.get_object()
        doctor.is_on_vacation = True
        doctor.save()
        return Response({"status": "El doctor esta en vacaiones"})

    @action(["POST"], detail=True, url_path="set-off-vacation")
    def set_off_vacation(self, request, pk):
        doctor = self.get_object()
        doctor.is_on_vacation = False
        doctor.save()
        return Response({"status": "El doctor No esta en vacaciones"})

    @action(
        ["POST", "GET", "DELETE"], detail=True, serializer_class=AppointmentSerializer
    )
    def appointments(self, request, pk):
        doctor = self.get_object()

        if request.method == "POST":
            data = request.data.copy()
            data["doctor"] = doctor.id
            serializer = AppointmentSerializer(data=data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        if request.method == "GET":
            appointments = Appointment.objects.filter(doctor=doctor)
            serializer = AppointmentSerializer(appointments, many=True)
            return Response(serializer.data)

        if request.method == "DELETE":
            appointment_id = request.query_params.get("appointment_id")

            if not appointment_id:
                return Response(
                    {"error": "Debes proporcionar el appointment_id para eliminar."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            try:
                # Buscamos la cita que pertenezca a ese doctor Y tenga ese ID
                appointment = Appointment.objects.get(id=appointment_id, doctor=doctor)
                appointment.delete()
                return Response(status=status.HTTP_204_NO_CONTENT)
            except Appointment.DoesNotExist:
                return Response(
                    {"error": "La cita no existe o no pertenece a este doctor."},
                    status=status.HTTP_404_NOT_FOUND,
                )


class DepartmentViewSet(viewsets.ModelViewSet):
    serializer_class = DepartmentSerializer
    queryset = Department.objects.all()


class DoctorAvailabilityViewSet(viewsets.ModelViewSet):
    serializer_class = DoctorAvailabilitySerializer
    queryset = DoctorAvailability.objects.all()


class MedicalNoteViewSet(viewsets.ModelViewSet):
    serializer_class = MedicalNoteSerializer
    queryset = MedicalNote.objects.all()

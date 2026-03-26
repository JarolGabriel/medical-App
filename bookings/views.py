from rest_framework import generics

from .models import Appointment, MedicalNote
from .serializers import (
    AppointmentCreateSerializer,
    AppointmentSerializer,
    MedicalNoteSerializer,
)


class AppointmentListCreateAPIView(generics.ListCreateAPIView):
    """
    API endpoint for listing and creating appointments.

    GET: Returns a list of all appointments with full details
    POST: Creates a new appointment
    """

    queryset = (
        Appointment.objects.select_related("patient", "doctor")
        .prefetch_related("medical_notes")
        .all()
    )

    def get_serializer_class(self):
        """
        Use different serializers for list and create operations.
        - GET (list): AppointmentSerializer with nested details
        - POST (create): AppointmentCreateSerializer (simpler payload)
        """
        if self.request.method == "POST":
            return AppointmentCreateSerializer
        return AppointmentSerializer


class AppointmentRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    API endpoint for retrieving, updating, or deleting an appointment.

    GET: Returns a single appointment with full details (doctor, patient, medical notes)
    PUT: Updates an appointment (all fields)
    PATCH: Partially updates an appointment
    DELETE: Deletes an appointment
    """

    queryset = (
        Appointment.objects.select_related("patient", "doctor")
        .prefetch_related("medical_notes")
        .all()
    )
    serializer_class = AppointmentSerializer


class MedicalNoteListCreateAPIView(generics.ListCreateAPIView):
    """
    API endpoint for listing and creating medical notes.

    GET: Returns all medical notes
    POST: Creates a new medical note
    """

    queryset = MedicalNote.objects.select_related("appointment").all()
    serializer_class = MedicalNoteSerializer


class MedicalNoteRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    API endpoint for retrieving, updating, or deleting a medical note.

    GET: Returns a single medical note
    PUT: Updates a medical note
    PATCH: Partially updates a medical note
    DELETE: Deletes a medical note
    """

    queryset = MedicalNote.objects.select_related("appointment").all()
    serializer_class = MedicalNoteSerializer

from rest_framework import generics

from .models import Patient
from .serializers import PatientSerializer


class PatientListCreateAPIView(generics.ListCreateAPIView):
    """
    API endpoint that allows patients to be viewed or created.

    GET: Returns a list of all patients
    POST: Creates a new patient
    """

    queryset = Patient.objects.all()
    serializer_class = PatientSerializer


class PatientRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    API endpoint that allows a patient to be retrieved, updated or deleted.

    GET: Returns a single patient by ID
    PUT: Updates an existing patient
    PATCH: Partially updates an existing patient
    DELETE: Deletes a patient
    """

    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    lookup_field = "pk"

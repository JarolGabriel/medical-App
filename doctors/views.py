from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Department, Doctor, DoctorAvailability, MedicalNote
from .serializers import (
    DepartmentSerializer,
    DoctorAvailabilitySerializer,
    DoctorSerializer,
    MedicalNoteSerializer,
)


class ListDoctorsView(APIView):
    allowed_methods = ["GET", "POST"]

    def get(self, request):
        doctors = Doctor.objects.all()
        serializer = DoctorSerializer(doctors, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = DoctorSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "DELETE"])
def detail_doctor(request, pk):
    try:
        doctor = Doctor.objects.get(id=pk)
    except Doctor.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = DoctorSerializer(doctor)
        return Response(serializer.data)

    elif request.method == "PUT":
        serializer = DoctorSerializer(instance=doctor, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "DELETE":
        doctor.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ========== DEPARTMENTS VIEWS ==========
class ListDepartmentsView(APIView):
    """
    GET: Lista todos los departamentos
    POST: Crea un nuevo departamento
    """

    allowed_methods = ["GET", "POST"]

    def get(self, request):
        departments = Department.objects.all()
        serializer = DepartmentSerializer(departments, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = DepartmentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class DetailDepartmentView(APIView):
    """
    GET: Obtiene un departamento específico
    PUT: Actualiza un departamento
    DELETE: Elimina un departamento
    """

    allowed_methods = ["GET", "PUT", "DELETE"]

    def get_object(self, pk):
        """Helper method para obtener el departamento o retornar 404"""
        try:
            return Department.objects.get(id=pk)
        except Department.DoesNotExist:
            return None

    def get(self, request, pk):
        department = self.get_object(pk)
        if department is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = DepartmentSerializer(department)
        return Response(serializer.data)

    def put(self, request, pk):
        department = self.get_object(pk)
        if department is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = DepartmentSerializer(instance=department, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        department = self.get_object(pk)
        if department is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        department.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ========== DOCTOR AVAILABILITIES VIEWS ==========
class ListDoctorAvailabilitiesView(APIView):
    """
    GET: Lista todas las disponibilidades
    POST: Crea una nueva disponibilidad
    """

    allowed_methods = ["GET", "POST"]

    def get(self, request):
        availabilities = DoctorAvailability.objects.all()
        serializer = DoctorAvailabilitySerializer(availabilities, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = DoctorAvailabilitySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class DetailDoctorAvailabilityView(APIView):
    """
    GET: Obtiene una disponibilidad específica
    PUT: Actualiza una disponibilidad
    DELETE: Elimina una disponibilidad
    """

    allowed_methods = ["GET", "PUT", "DELETE"]

    def get_object(self, pk):
        try:
            return DoctorAvailability.objects.get(id=pk)
        except DoctorAvailability.DoesNotExist:
            return None

    def get(self, request, pk):
        availability = self.get_object(pk)
        if availability is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = DoctorAvailabilitySerializer(availability)
        return Response(serializer.data)

    def put(self, request, pk):
        availability = self.get_object(pk)
        if availability is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = DoctorAvailabilitySerializer(
            instance=availability, data=request.data
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        availability = self.get_object(pk)
        if availability is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        availability.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ========== MEDICAL NOTES VIEWS ==========
class ListMedicalNotesView(APIView):
    """
    GET: Lista todas las notas médicas
    POST: Crea una nueva nota médica
    """

    allowed_methods = ["GET", "POST"]

    def get(self, request):
        notes = MedicalNote.objects.all()
        serializer = MedicalNoteSerializer(notes, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MedicalNoteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class DetailMedicalNoteView(APIView):
    """
    GET: Obtiene una nota médica específica
    PUT: Actualiza una nota médica
    DELETE: Elimina una nota médica
    """

    allowed_methods = ["GET", "PUT", "DELETE"]

    def get_object(self, pk):
        try:
            return MedicalNote.objects.get(id=pk)
        except MedicalNote.DoesNotExist:
            return None

    def get(self, request, pk):
        note = self.get_object(pk)
        if note is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = MedicalNoteSerializer(note)
        return Response(serializer.data)

    def put(self, request, pk):
        note = self.get_object(pk)
        if note is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = MedicalNoteSerializer(instance=note, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        note = self.get_object(pk)
        if note is None:
            return Response(status=status.HTTP_404_NOT_FOUND)

        note.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

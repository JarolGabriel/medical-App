from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from doctors.models import Department, Doctor
from patients.models import Patient


class DoctorViewSetTests(TestCase):
    def setUp(self):

        self.department = Department.objects.create(
            name="Cardiología", description="Departamento de prueba"
        )
        self.patient = Patient.objects.create(
            first_name="Luis",
            last_name="Martines",
            date_of_birth="1990-09-19",
            contact_number="1205123443",
            email="example@example.com",
            address="Direccion de prueba 1234",
            medical_history="NInguna por ahora ",
        )

        self.doctor = Doctor.objects.create(
            first_name="Oscar",
            last_name="Barajas",
            qualification="Profesional",
            contact_number="1234456567677",
            email="example2@example.com",
            address="Medellin",
            biography="doctor con anos de experiensa ",
            hire_date="2020-05-05",
            is_on_vacation=False,
            department=self.department,
        )

        self.client = APIClient()

    def test_list_should_return_200(self):
        url = reverse("doctor-appointments", kwargs={"pk": self.doctor.id})

        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

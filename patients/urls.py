from rest_framework.routers import DefaultRouter

from patients.viewsets import InsuranceViewSet, MedicalRecordViewSet, PatientViewSet

router = DefaultRouter()

router.register("", PatientViewSet, basename="patient")
router.register("insurances", InsuranceViewSet, basename="insurance")
router.register("medical-records", MedicalRecordViewSet, basename="medical-record")

urlpatterns = router.urls


# urlpatterns = [
#     path("patients/", views.PatientListCreateAPIView.as_view(), name="patient-list"),
#     path(
#         "patients/<int:pk>/",
#         views.PatientRetrieveUpdateDestroyAPIView.as_view(),
#         name="patient-detail",
#     ),
# ]

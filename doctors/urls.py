from rest_framework.routers import DefaultRouter

# from .views import (
#     DetailDepartmentView,
#     DetailDoctorAvailabilityView,
#     DetailMedicalNoteView,
#     ListDepartmentsView,
#     ListDoctorAvailabilitiesView,
#     ListMedicalNotesView,
# )
from .viewsets import (
    DepartmentViewSet,
    DoctorAvailabilityViewSet,
    DoctorViewSet,
    MedicalNoteViewSet,
)

router = DefaultRouter()
router.register("", DoctorViewSet)
router.register("departments", DepartmentViewSet)
router.register("doctoravailabilities", DoctorAvailabilityViewSet)
router.register("medicalnotes", MedicalNoteViewSet)

urlpatterns = router.urls


# urlpatterns = [
# Doctors
# path("", ListDoctorsView.as_view(), name="list_doctors"),
# path("<int:pk>/", detail_doctor, name="detail_doctor"),
# Departments
# path("departments/", ListDepartmentsView.as_view(), name="list_departments"),
# path(
#     "departments/<int:pk>/",
#     DetailDepartmentView.as_view(),
#     name="detail_department",
# ),
# Doctor Availabilities
# path(
#     "doctoravailabilities/",
#     ListDoctorAvailabilitiesView.as_view(),
#     name="list_doctor_availabilities",
# ),
# path(
#     "doctoravailabilities/<int:pk>/",
#     DetailDoctorAvailabilityView.as_view(),
#     name="detail_doctor_availability",
# ),
# # Medical Notes
# path("medicalnotes/", ListMedicalNotesView.as_view(), name="list_medical_notes"),
# path(
#     "medicalnotes/<int:pk>/",
#     DetailMedicalNoteView.as_view(),
#     name="detail_medical_note",
# ),
# ]

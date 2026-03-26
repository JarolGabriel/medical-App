from django.urls import path

from . import views

app_name = "bookings"

urlpatterns = [
    # Appointment endpoints
    path(
        "appointments/",
        views.AppointmentListCreateAPIView.as_view(),
        name="appointment-list",
    ),
    path(
        "appointments/<int:pk>/",
        views.AppointmentRetrieveUpdateDestroyAPIView.as_view(),
        name="appointment-detail",
    ),
    # Medical Note endpoints
    path(
        "medical-notes/",
        views.MedicalNoteListCreateAPIView.as_view(),
        name="medical-note-list",
    ),
    path(
        "medical-notes/<int:pk>/",
        views.MedicalNoteRetrieveUpdateDestroyAPIView.as_view(),
        name="medical-note-detail",
    ),
]

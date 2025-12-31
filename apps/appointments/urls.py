from django.urls import path
from .views import (
    CreateAppointmentView,
    DoctorAppointmentUpdateView,
    PatientAppointmentListView
)

urlpatterns = [
    path("create/", CreateAppointmentView.as_view()),
    path("<int:pk>/update/", DoctorAppointmentUpdateView.as_view()),
    path("my/", PatientAppointmentListView.as_view()),
]

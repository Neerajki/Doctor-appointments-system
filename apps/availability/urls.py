from django.urls import path
from .views import CreateAvailabilityView, PublicDoctorSlotsView

urlpatterns = [
    path("create/", CreateAvailabilityView.as_view()),
    path("doctor/<int:doctor_id>/", PublicDoctorSlotsView.as_view()),
]

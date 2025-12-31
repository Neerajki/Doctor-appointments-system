from django.urls import path
from .views import (
    DoctorProfileView,
    DoctorListView,
    DoctorVerifyView
)

urlpatterns = [
    path("me/", DoctorProfileView.as_view()),
    path("list/", DoctorListView.as_view()),
    path("<int:pk>/verify/", DoctorVerifyView.as_view()),
]

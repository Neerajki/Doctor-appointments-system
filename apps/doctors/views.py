from rest_framework.generics import (
    CreateAPIView,
    ListAPIView,
    RetrieveUpdateAPIView
)
from rest_framework.permissions import IsAuthenticated,AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Doctor
from .serializers import DoctorSerializer
from .permissions import IsDoctor, IsAdmin


# Doctor creates/updates own profile
class DoctorProfileView(RetrieveUpdateAPIView):
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated, IsDoctor]

    def get_object(self):
        return Doctor.objects.get(user=self.request.user)

    # def get_object(self):
    #     doctor, created = Doctor.objects.get_or_create(
    #         user=self.request.user,
    #         defaults={
    #             "full_name": self.request.user.email,
    #             "hospital_name": "",
    #             "specialization": "",
    #             "experience_years": 0,
    #             "consultation_fee": 0
    #         }
    #     )
    #     return doctor


# Admin verifies doctor
class DoctorVerifyView(RetrieveUpdateAPIView):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    def perform_update(self, serializer):
        serializer.save(is_verified=True)


# Public doctor listing
class DoctorListView(ListAPIView):
    queryset = Doctor.objects.filter(is_verified=True, is_active=True)
    serializer_class = DoctorSerializer
    permission_classes = [AllowAny]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_fields = ["specialization", "hospital_name"]
    search_fields = ["full_name", "specialization"]
    ordering_fields = ["consultation_fee", "experience_years"]

from rest_framework.generics import CreateAPIView, ListAPIView, UpdateAPIView
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from django.shortcuts import get_object_or_404

from .models import Appointment
from .serializers import (
    AppointmentCreateSerializer,
    AppointmentSerializer
)
from .permissions import IsPatient, IsDoctor
from apps.availability.models import DoctorSlot

class CreateAppointmentView(CreateAPIView):
    serializer_class = AppointmentCreateSerializer
    permission_classes = [IsAuthenticated, IsPatient]
    
    

    def get_permissions(self):
        perms = super().get_permissions()
        print("User:", self.request.user)
        print("Authenticated:", self.request.user.is_authenticated)
        print("Role:", getattr(self.request.user, 'role', None))
        return perms

    @transaction.atomic
    def perform_create(self, serializer):
        slot = DoctorSlot.objects.select_for_update().get(
            id=self.request.data["slot"]
        )

        if slot.is_booked:
            raise ValueError("Slot already booked")

        slot.is_booked = True
        slot.save()

        serializer.save(
            patient=self.request.user,
            doctor=slot.availability.doctor,
            slot=slot
        )
class DoctorAppointmentUpdateView(UpdateAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated, IsDoctor]
    queryset = Appointment.objects.all()

    def perform_update(self, serializer):
        serializer.save()
class PatientAppointmentListView(ListAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Appointment.objects.filter(
            patient=self.request.user
        )

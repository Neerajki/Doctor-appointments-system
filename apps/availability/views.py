from rest_framework.generics import CreateAPIView, ListAPIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db import transaction

from .models import DoctorAvailability, DoctorSlot
from .serializers import DoctorAvailabilitySerializer
from .permissions import IsDoctor
from .utils import generate_slots


class CreateAvailabilityView(CreateAPIView):
    serializer_class = DoctorAvailabilitySerializer
    permission_classes = [IsAuthenticated, IsDoctor]

    @transaction.atomic
    def perform_create(self, serializer):
        availability = serializer.save(
            doctor=self.request.user.doctor_profile
        )

        slots = generate_slots(
            availability.start_time,
            availability.end_time
        )

        DoctorSlot.objects.bulk_create([
            DoctorSlot(
                availability=availability,
                slot_time=slot
            )
            for slot in slots
        ])


class PublicDoctorSlotsView(ListAPIView):
    serializer_class = DoctorAvailabilitySerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return DoctorAvailability.objects.filter(
            doctor_id=self.kwargs["doctor_id"],
            is_active=True
        )

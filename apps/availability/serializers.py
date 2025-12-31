from rest_framework import serializers
from .models import DoctorAvailability, DoctorSlot


class DoctorSlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorSlot
        fields = ["id", "slot_time", "is_booked"]


class DoctorAvailabilitySerializer(serializers.ModelSerializer):
    slots = DoctorSlotSerializer(many=True, read_only=True)

    class Meta:
        model = DoctorAvailability
        fields = [
            "id",
            "date",
            "start_time",
            "end_time",
            "slots"
        ]

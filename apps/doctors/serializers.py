from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = [
            "id",
            "full_name",
            "hospital_name",
            "specialization",
            "experience_years",
            "consultation_fee",
            "profile_image",
            "is_verified",
        ]
        read_only_fields = ["is_verified"]

from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


class Doctor(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="doctor_profile"
    )

    full_name = models.CharField(max_length=100)
    hospital_name = models.CharField(max_length=150)
    specialization = models.CharField(max_length=100)

    experience_years = models.PositiveIntegerField()
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2)

    profile_image = models.ImageField(
        upload_to="doctors/",
        null=True,
        blank=True
    )

    is_verified = models.BooleanField(default=False)  # admin approval
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["specialization"]),
            models.Index(fields=["hospital_name"]),
        ]

    def __str__(self):
        return f"{self.full_name} - {self.specialization}"

from django.db import models
from apps.doctors.models import Doctor


class DoctorAvailability(models.Model):
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name="availabilities"
    )

    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ("doctor", "date", "start_time", "end_time")
        indexes = [
            models.Index(fields=["doctor", "date"]),
        ]

    def __str__(self):
        return f"{self.doctor} | {self.date} {self.start_time}-{self.end_time}"


class DoctorSlot(models.Model):
    availability = models.ForeignKey(
        DoctorAvailability,
        on_delete=models.CASCADE,
        related_name="slots"
    )

    slot_time = models.TimeField()
    is_booked = models.BooleanField(default=False)

    class Meta:
        unique_together = ("availability", "slot_time")
        indexes = [
            models.Index(fields=["slot_time"]),
        ]

    def __str__(self):
        return f"{self.slot_time} - Booked: {self.is_booked}"

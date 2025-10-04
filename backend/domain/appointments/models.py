from django.db import models
from config.models import BaseModel


class Appointment(BaseModel):
    provider_name = models.CharField(max_length=255)
    appointment_time = models.DateTimeField()
    client_email = models.EmailField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-appointment_time"]

    def __str__(self):
        return f"{self.provider_name} - {self.client_email} at {self.appointment_time}"

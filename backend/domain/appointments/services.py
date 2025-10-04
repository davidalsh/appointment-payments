from typing import List
from django.utils import timezone
from domain.appointments.models import Appointment
from domain.exceptions import AppointmentException


class AppointmentService:
    """Service for managing appointments."""

    def create_appointment(
        self, provider_name: str, appointment_time, client_email: str, price: float
    ) -> Appointment:
        if appointment_time <= timezone.now():
            raise AppointmentException(
                "Appointment time must be in the future", code="INVALID_TIME"
            )
        if price <= 0:
            raise AppointmentException("Price must be greater than 0", code="INVALID_PRICE")

        appointment = Appointment.objects.create(
            provider_name=provider_name,
            appointment_time=appointment_time,
            client_email=client_email,
            price=price,
        )

        return appointment

    @staticmethod
    def get_all_appointments() -> List[Appointment]:
        return list(Appointment.objects.filter(active=True))

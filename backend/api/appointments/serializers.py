from rest_framework import serializers
from domain.appointments.models import Appointment


class CreateAppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ["provider_name", "appointment_time", "client_email", "price"]


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = [
            "id",
            "provider_name",
            "appointment_time",
            "client_email",
            "price",
            "created_at",
            "updated_at",
        ]

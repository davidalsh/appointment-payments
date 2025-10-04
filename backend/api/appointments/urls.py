from django.urls import path
from api.appointments.views import AppointmentAPI

urlpatterns = [
    path("appointments/", AppointmentAPI.as_view(), name="appointment-list-create"),
]

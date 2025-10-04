from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from dependency_injector.wiring import inject, Provide
from domain.container import Container
from domain.appointments.services import AppointmentService
from api.appointments.serializers import CreateAppointmentSerializer, AppointmentSerializer


class AppointmentAPI(APIView):
    @inject
    def get(
        self,
        request,
        appointment_service: AppointmentService = Provide[Container.appointment_service],
    ):
        appointments = appointment_service.get_all_appointments()
        serializer = AppointmentSerializer(appointments, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @inject
    def post(
        self,
        request,
        appointment_service: AppointmentService = Provide[Container.appointment_service],
    ):
        input_serializer = CreateAppointmentSerializer(data=request.data)
        input_serializer.is_valid(raise_exception=True)

        appointment = appointment_service.create_appointment(
            provider_name=input_serializer.validated_data["provider_name"],
            appointment_time=input_serializer.validated_data["appointment_time"],
            client_email=input_serializer.validated_data["client_email"],
            price=input_serializer.validated_data["price"],
        )

        serializer = AppointmentSerializer(appointment)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from dependency_injector.wiring import inject, Provide
from domain.container import Container
from domain.payments.services import PaymentService
from api.payments.serializers import CheckoutRequestSerializer, CheckoutResponseSerializer


class CheckoutSessionAPI(APIView):
    @inject
    def post(
        self,
        request,
        appointment_id,
        payment_service: PaymentService = Provide[Container.payment_service],
    ):
        input_serializer = CheckoutRequestSerializer(data=request.data)
        input_serializer.is_valid(raise_exception=True)

        success_url = input_serializer.validated_data["success_url"]
        cancel_url = input_serializer.validated_data["cancel_url"]

        session = payment_service.create_checkout_session(
            appointment_id=appointment_id, success_url=success_url, cancel_url=cancel_url
        )

        response_data = {
            "session_id": session["session_id"],
            "checkout_url": session["checkout_url"],
            "status": session["status"],
            "appointment_id": appointment_id,
        }

        serializer = CheckoutResponseSerializer(data=response_data)
        serializer.is_valid(raise_exception=True)

        return Response(serializer.data, status=status.HTTP_201_CREATED)

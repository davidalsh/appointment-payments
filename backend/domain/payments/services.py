from uuid import UUID

import stripe
from django.conf import settings
from django.db import transaction
from domain.exceptions import PaymentException
from domain.appointments.models import Appointment


class PaymentService:
    """Service for handling payment operations using Stripe."""

    def __init__(self):
        self.stripe = stripe
        self.stripe.api_key = settings.STRIPE_API_KEY

    @transaction.atomic
    def create_checkout_session(
        self, appointment_id: UUID, success_url: str, cancel_url: str, currency: str = "usd"
    ) -> dict:
        appointment = Appointment.objects.select_for_update().get(id=appointment_id, active=True)

        price_in_cents = int(appointment.price * 100)
        try:
            session = self.stripe.checkout.Session.create(
                payment_method_types=["card"],
                line_items=[
                    {
                        "price_data": {
                            "currency": currency,
                            "product_data": {
                                "name": f"Appointment with {appointment.provider_name}",
                                "description": f"Appointment on {appointment.appointment_time}",
                            },
                            "unit_amount": price_in_cents,
                        },
                        "quantity": 1,
                    }
                ],
                mode="payment",
                success_url=success_url,
                cancel_url=cancel_url,
                customer_email=appointment.client_email,
                metadata={
                    "appointment_id": str(appointment.id),
                    "provider_name": appointment.provider_name,
                    "appointment_time": appointment.appointment_time.isoformat(),
                    "client_email": appointment.client_email,
                },
            )

            appointment.active = False
            appointment.save()

            return {
                "session_id": session.id,
                "checkout_url": session.url,
                "status": session.status,
            }
        except stripe.error.StripeError as e:
            raise PaymentException(f"Stripe error: {str(e)}", code="STRIPE_ERROR")

    def retrieve_session(self, session_id: str) -> dict:
        try:
            session = self.stripe.checkout.Session.retrieve(session_id)
            return {
                "session_id": session.id,
                "payment_status": session.payment_status,
                "customer_email": session.customer_email,
                "amount_total": session.amount_total,
            }
        except stripe.error.StripeError as e:
            raise PaymentException(f"Stripe error: {str(e)}", code="STRIPE_ERROR")

from django.urls import path
from api.payments.views import CheckoutSessionAPI

urlpatterns = [
    path(
        "checkout-session/<uuid:appointment_id>/",
        CheckoutSessionAPI.as_view(),
        name="checkout-session",
    ),
]

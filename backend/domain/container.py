from dependency_injector import containers, providers
from domain.payments.services import PaymentService
from domain.appointments.services import AppointmentService


class Container(containers.DeclarativeContainer):
    """
    Container for managing service dependencies.
    """

    payment_service = providers.Singleton(PaymentService)
    appointment_service = providers.Singleton(AppointmentService)


container = Container()

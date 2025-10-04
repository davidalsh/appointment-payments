class DomainException(Exception):
    """Base exception for all domain-related errors."""

    def __init__(self, message: str, code: str = None):
        self.message = message
        self.code = code
        super().__init__(self.message)


class PaymentException(DomainException):
    """Exception for payment-related errors."""

    pass


class AppointmentException(DomainException):
    """Exception for appointment-related errors."""

    pass

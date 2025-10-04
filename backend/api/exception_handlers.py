from django.core.exceptions import ObjectDoesNotExist
from rest_framework.response import Response
from rest_framework.views import exception_handler
from rest_framework import status
from rest_framework import exceptions
from django.http import Http404

from domain.exceptions import DomainException


def custom_exception_handler(exc, context):

    if isinstance(exc, Http404):
        exc = exceptions.NotFound()

    if isinstance(exc, ObjectDoesNotExist):
        exc = exceptions.NotFound("Object does not exist. Make sure provided data is correct.")

    if isinstance(exc, DomainException):
        return Response(
            {"error": exc.message, "code": exc.code}, status=status.HTTP_400_BAD_REQUEST
        )

    return exception_handler(exc, context)

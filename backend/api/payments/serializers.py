from rest_framework import serializers


class CheckoutRequestSerializer(serializers.Serializer):
    success_url = serializers.URLField(required=True)
    cancel_url = serializers.URLField(required=True)


class CheckoutResponseSerializer(serializers.Serializer):
    session_id = serializers.CharField()
    checkout_url = serializers.URLField()
    status = serializers.CharField()
    appointment_id = serializers.UUIDField()

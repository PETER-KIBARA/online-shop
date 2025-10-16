import stripe
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from orders.models import Order
from .models import Payment


@method_decorator(csrf_exempt, name='dispatch')
class StripeWebhookView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request, *args, **kwargs):
        payload = request.body
        sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
        endpoint_secret = getattr(settings, 'STRIPE_WEBHOOK_SECRET', None)
        event = None

        try:
            if endpoint_secret:
                event = stripe.Webhook.construct_event(payload, sig_header, endpoint_secret)
            else:
                event = stripe.Event.construct_from(request.data, stripe.api_key)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)

        if event and event.get('type') == 'checkout.session.completed':
            session = event['data']['object']
            order_id = session.get('metadata', {}).get('order_id')
            payment_intent = session.get('payment_intent')
            if order_id:
                try:
                    order = Order.objects.get(id=order_id)
                    order.status = Order.Status.PAID
                    order.payment_id = str(payment_intent)
                    order.save(update_fields=["status", "payment_id"])
                    Payment.objects.update_or_create(
                        order=order,
                        defaults={
                            'provider': 'stripe',
                            'provider_payment_id': str(payment_intent),
                            'status': Payment.Status.SUCCEEDED,
                            'metadata': session,
                        }
                    )
                except Order.DoesNotExist:
                    pass

        return Response({"received": True})



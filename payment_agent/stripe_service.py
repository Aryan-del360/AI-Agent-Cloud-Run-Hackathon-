import stripe
import os
from dotenv import load_dotenv

load_dotenv()

class StripePaymentService:
    def __init__(self):
        stripe.api_key = os.getenv("STRIPE_SECRET_KEY")
        if not stripe.api_key:
            raise ValueError("STRIPE_SECRET_KEY not found in environment variables.")
        self.publishable_key = os.getenv("STRIPE_PUBLISHABLE_KEY")
        if not self.publishable_key:
            raise ValueError("STRIPE_PUBLISHABLE_KEY not found in environment variables.")
        self.webhook_secret = os.getenv("STRIPE_WEBHOOK_SECRET")
        if not self.webhook_secret:
            raise ValueError("STRIPE_WEBHOOK_SECRET not found in environment variables.")

    def create_payment_intent(self, amount: int, currency: str, idempotency_key: str = None):
        try:
            intent = stripe.PaymentIntent.create(
                amount=amount,
                currency=currency,
                metadata={'integration_check': 'accept_a_payment'},
                idempotency_key=idempotency_key
            )
            return intent
        except stripe.error.CardError as e:
            # Since it's a decline, stripe.error.CardError will be caught
            print(f"A payment error occurred: {e.user_message}")
            raise
        except stripe.error.StripeError as e:
            # Display a very generic error to the user, and maybe send
            # yourself an email
            print(f"Something else went wrong: {e.user_message}")
            raise

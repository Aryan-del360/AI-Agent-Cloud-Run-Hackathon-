import os
from dotenv import load_dotenv
from razorpay_service import RazorpayService, RazorpayError, InvalidWebhookSignatureError
import json
import hmac
import hashlib

# Load environment variables from .env file
load_dotenv()

def main():
    print("Payment Agent is running.")

    # Initialize RazorpayService
    try:
        razorpay_service = RazorpayService(
            key_id=os.getenv("RAZORPAY_KEY_ID"),
            key_secret=os.getenv("RAZORPAY_KEY_SECRET"),
            webhook_secret=os.getenv("RAZORPAY_WEBHOOK_SECRET"),
            test_mode=True  # Set to False for production
        )
        print("RazorpayService initialized successfully.")
    except ValueError as e:
        print(f"Error initializing RazorpayService: {e}")
        return

    # Example: Create an order
    try:
        print("\nAttempting to create an order...")
        order = razorpay_service.create_order(amount=10000, currency="INR", receipt="receipt#1")
        print(f"Order created successfully: {order}")
    except RazorpayError as e:
        print(f"Error creating order: {e}")
    except ConnectionError as e:
        print(f"Connection error: {e}")

    # Example: Handle a webhook (this is a simulated example)
    print("\nAttempting to handle a simulated webhook...")
    simulated_webhook_body = json.dumps({
        "entity": "event",
        "account_id": "acc_xxxxxxxxxxxxxx",
        "event": "payment.authorized",
        "contains": ["payment"],
        "payload": {
            "payment": {
                "entity": {
                    "id": "pay_xxxxxxxxxxxxxx",
                    "entity": "payment",
                    "amount": 10000,
                    "currency": "INR",
                    "status": "authorized",
                    "order_id": "order_xxxxxxxxxxxxxx",
                    "international": False,
                    "method": "upi",
                    "amount_refunded": 0,
                    "refund_status": None,
                    "captured": False,
                    "description": "Test payment",
                    "card_id": None,
                    "bank": None,
                    "wallet": None,
                    "vpa": "test@upi",
                    "email": "test@example.com",
                    "contact": "+919876543210",
                    "notes": [],
                    "fee": 236,
                    "tax": 36,
                    "error_code": None,
                    "error_description": None,
                    "error_source": None,
                    "error_step": None,
                    "error_reason": None,
                    "acquirer_data": {
                        "rrn": "123456789012"
                    },
                    "created_at": 1678886400
                }
            }
        },
        "created_at": 1678886400
    }).encode('utf-8')

    # For demonstration, let's use a dummy signature. In a real scenario, this comes from the request header.
    # To make this example runnable, we need a valid webhook_secret and then generate a signature.
    # Let's assume a dummy signature for now, which will fail verification unless RAZORPAY_WEBHOOK_SECRET is set correctly.
    dummy_razorpay_signature = "dummy_signature_for_testing"

    # If you have a real webhook secret, you can generate a valid signature for testing like this:
    # if razorpay_service.webhook_secret:
    #     expected_signature = hmac.new(
    #         razorpay_service.webhook_secret.encode(),
    #         simulated_webhook_body,
    #         hashlib.sha256
    #     ).hexdigest()
    #     dummy_razorpay_signature = expected_signature


    try:
        webhook_data = razorpay_service.handle_webhook(simulated_webhook_body, dummy_razorpay_signature)
        print(f"Webhook handled successfully: {webhook_data}")
    except InvalidWebhookSignatureError as e:
        print(f"Error handling webhook: {e}. Please ensure RAZORPAY_WEBHOOK_SECRET is correctly set and the signature is valid.")
    except Exception as e:
        print(f"An unexpected error occurred while handling webhook: {e}")


if __name__ == "__main__":
    main()
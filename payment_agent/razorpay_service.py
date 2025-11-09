import os
import hmac
import hashlib
import json
import requests
from typing import Dict, Any, Optional

class RazorpayService:
    BASE_URL = "https://api.razorpay.com/v1"

    def __init__(self, key_id: Optional[str] = None, key_secret: Optional[str] = None, webhook_secret: Optional[str] = None, test_mode: bool = False):
        self.key_id = key_id or os.getenv("RAZORPAY_KEY_ID")
        self.key_secret = key_secret or os.getenv("RAZORPAY_KEY_SECRET")
        self.webhook_secret = webhook_secret or os.getenv("RAZORPAY_WEBHOOK_SECRET")
        self.test_mode = test_mode

        if not self.key_id or not self.key_secret:
            raise ValueError("RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET must be provided or set as environment variables.")

    def _make_request(self, method: str, endpoint: str, data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        url = f"{self.BASE_URL}/{endpoint}"
        auth = (self.key_id, self.key_secret)
        headers = {"Content-Type": "application/json"}

        try:
            response = requests.request(method, url, auth=auth, headers=headers, json=data)
            response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)
            return response.json()
        except requests.exceptions.HTTPError as e:
            error_response = e.response.json()
            print(f"Razorpay API Error: {error_response}")
            raise RazorpayError(error_response.get("error", {}).get("description", "An unknown Razorpay error occurred")) from e
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            raise ConnectionError(f"Failed to connect to Razorpay API: {e}") from e

    def create_order(self, amount: int, currency: str, receipt: str, **kwargs) -> Dict[str, Any]:
        """
        Creates a new order.
        amount: Amount in the smallest currency unit (e.g., paise for INR).
        currency: Currency code (e.g., "INR").
        receipt: A unique identifier for the order.
        """
        payload = {
            "amount": amount,
            "currency": currency,
            "receipt": receipt,
            **kwargs
        }
        return self._make_request("POST", "orders", data=payload)

    def verify_payment_signature(self, razorpay_order_id: str, razorpay_payment_id: str, razorpay_signature: str) -> bool:
        """
        Verifies the payment signature.
        """
        if not self.webhook_secret:
            raise ValueError("RAZORPAY_WEBHOOK_SECRET must be provided for signature verification.")

        message = f"{razorpay_order_id}|{razorpay_payment_id}"
        expected_signature = hmac.new(
            self.webhook_secret.encode(),
            message.encode(),
            hashlib.sha256
        ).hexdigest()
        return hmac.compare_digest(expected_signature, razorpay_signature)

    def capture_payment(self, payment_id: str, amount: int, currency: str) -> Dict[str, Any]:
        """
        Captures a payment.
        """
        payload = {
            "amount": amount,
            "currency": currency
        }
        return self._make_request("POST", f"payments/{payment_id}/capture", data=payload)

    def create_refund(self, payment_id: str, amount: Optional[int] = None, **kwargs) -> Dict[str, Any]:
        """
        Initiates a refund for a payment.
        """
        payload = {}
        if amount:
            payload["amount"] = amount
        payload.update(kwargs)
        return self._make_request("POST", f"payments/{payment_id}/refund", data=payload)

    def fetch_payment_details(self, payment_id: str) -> Dict[str, Any]:
        """
        Fetches details of a specific payment.
        """
        return self._make_request("GET", f"payments/{payment_id}")

    def handle_webhook(self, request_body: bytes, razorpay_signature: str) -> Dict[str, Any]:
        """
        Handles incoming webhooks and verifies their signature.
        """
        if not self.webhook_secret:
            raise ValueError("RAZORPAY_WEBHOOK_SECRET must be provided for webhook signature verification.")

        expected_signature = hmac.new(
            self.webhook_secret.encode(),
            request_body,
            hashlib.sha256
        ).hexdigest()

        if not hmac.compare_digest(expected_signature, razorpay_signature):
            raise InvalidWebhookSignatureError("Webhook signature verification failed.")

        return json.loads(request_body.decode('utf-8'))

    def create_subscription(self, plan_id: str, total_count: int, customer_notify: int = 1, **kwargs) -> Dict[str, Any]:
        """
        Creates a new subscription.
        """
        payload = {
            "plan_id": plan_id,
            "total_count": total_count,
            "customer_notify": customer_notify,
            **kwargs
        }
        return self._make_request("POST", "subscriptions", data=payload)

    def fetch_settlement_details(self, settlement_id: str) -> Dict[str, Any]:
        """
        Fetches details of a specific settlement.
        """
        return self._make_request("GET", f"settlements/{settlement_id}")

class RazorpayError(Exception):
    """Custom exception for Razorpay API errors."""
    pass

class InvalidWebhookSignatureError(Exception):
    """Custom exception for invalid webhook signatures."""
    pass

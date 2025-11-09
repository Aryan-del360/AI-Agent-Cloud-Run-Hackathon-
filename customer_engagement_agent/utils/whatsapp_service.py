import os
import json
import hmac
import hashlib
import requests
from typing import Dict, Any, Optional

class WhatsAppService:
    def __init__(self):
        self.api_endpoint = "https://graph.facebook.com/v22.0"
        self.phone_number_id = os.getenv("WHATSAPP_PHONE_NUMBER_ID")
        self.whatsapp_business_account_id = os.getenv("WHATSAPP_BUSINESS_ACCOUNT_ID")
        self.access_token = os.getenv("WHATSAPP_ACCESS_TOKEN")
        self.app_secret = os.getenv("WHATSAPP_APP_SECRET") # Assuming app secret is needed for webhook signature verification

        if not all([self.phone_number_id, self.access_token, self.app_secret]):
            raise ValueError("Missing one or more WhatsApp environment variables: WHATSAPP_PHONE_NUMBER_ID, WHATSAPP_ACCESS_TOKEN, WHATSAPP_APP_SECRET")

        self.headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
        }

    def _send_message(self, to: str, message_type: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Helper method to send various types of messages.
        """
        url = f"{self.api_endpoint}/{self.phone_number_id}/messages"
        data = {
            "messaging_product": "whatsapp",
            "to": to,
            "type": message_type,
            **payload,
        }
        try:
            response = requests.post(url, headers=self.headers, json=data)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error sending message: {e}")
            if response is not None:
                print(f"Response content: {response.text}")
            raise

    def send_text_message(self, to: str, text_content: str) -> Dict[str, Any]:
        """
        Sends a text message to a given recipient.
        """
        payload = {"text": {"body": text_content}}
        return self._send_message(to, "text", payload)

    def send_template_message(self, to: str, template_name: str, language_code: str, components: Optional[list] = None) -> Dict[str, Any]:
        """
        Sends a template message to a given recipient.
        Components can include parameters for header, body, and buttons.
        Example components structure:
        [
            {
                "type": "body",
                "parameters": [
                    {
                        "type": "text",
                        "text": "value1"
                    },
                    {
                        "type": "text",
                        "text": "value2"
                    }
                ]
            },
            {
                "type": "button",
                "sub_type": "url",
                "index": 0,
                "parameters": [
                    {
                        "type": "text",
                        "text": "coupon_code"
                    }
                ]
            }
        ]
        """
        payload = {
            "template": {
                "name": template_name,
                "language": {"code": language_code},
                "components": components if components else []
            }
        }
        return self._send_message(to, "template", payload)

    def handle_webhook_message(self, request_body: Dict[str, Any]) -> None:
        """
        Handles incoming webhook messages. This method would typically parse the
        request_body and trigger appropriate actions based on the message content.
        For now, it just prints the incoming message.
        """
        print("Incoming WhatsApp Webhook Message:")
        print(json.dumps(request_body, indent=2))
        # Further logic to process messages would go here
        # e.g., parse message type, extract text, media, etc.
        # and then call other agents or functions to respond.

    def verify_webhook_signature(self, payload: bytes, signature: str) -> bool:
        """
        Verifies the X-Hub-Signature-256 header for incoming webhooks.
        """
        if not self.app_secret:
            print("WHATSAPP_APP_SECRET not set. Cannot verify webhook signature.")
            return False

        try:
            # The signature comes in the format "sha256=<hex_signature>"
            # We need to extract the hex_signature part
            if signature.startswith("sha256="):
                signature = signature[7:]

            expected_signature = hmac.new(
                self.app_secret.encode('utf-8'),
                payload,
                hashlib.sha256
            ).hexdigest()
            return hmac.compare_digest(expected_signature, signature)
        except Exception as e:
            print(f"Error verifying webhook signature: {e}")
            return False

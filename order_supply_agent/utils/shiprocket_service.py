import os
import json
import time
import requests
from typing import Dict, Any, Optional, Union

class ShipRocketService:
    def __init__(self):
        self.base_url = "https://apiv2.shiprocket.in/v1/external"
        self.email = os.getenv("SHIPROCKET_API_USER")
        self.password = os.getenv("SHIPROCKET_API_PASSWORD")
        self.token = None
        self.token_expiry = 0 # Unix timestamp

        if not all([self.email, self.password]):
            raise ValueError("Missing one or more ShipRocket environment variables: SHIPROCKET_API_USER, SHIPROCKET_API_PASSWORD")

        self.headers = {
            "Content-Type": "application/json",
        }

    def _refresh_token(self) -> None:
        """
        Authenticates with ShipRocket API and obtains an access token.
        Refreshes the token if it's expired or not yet obtained.
        """
        if self.token and self.token_expiry > time.time() + 60: # Refresh if less than 60 seconds to expiry
            return

        print("Refreshing ShipRocket API token...")
        auth_url = f"{self.base_url}/auth/login"
        payload = {
            "email": self.email,
            "password": self.password
        }
        try:
            response = requests.post(auth_url, json=payload)
            response.raise_for_status()
            data = response.json()
            self.token = data["token"]
            # ShipRocket token typically expires in 15 days (1296000 seconds)
            # We'll set expiry to 14 days from now to be safe
            self.token_expiry = time.time() + (14 * 24 * 60 * 60)
            self.headers["Authorization"] = f"Bearer {self.token}"
            print("ShipRocket API token refreshed successfully.")
        except requests.exceptions.RequestException as e:
            print(f"Error authenticating with ShipRocket API: {e}")
            if response is not None:
                print(f"Response content: {response.text}")
            raise

    def _make_request(self, method: str, endpoint: str, data: Optional[Dict[str, Any]] = None, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Helper method to make requests to the ShipRocket API, handling token refresh and rate limiting.
        """
        self._refresh_token()
        url = f"{self.base_url}/{endpoint}"
        
        for attempt in range(3): # Retry up to 3 times for rate limiting or transient errors
            try:
                if method == "POST":
                    response = requests.post(url, headers=self.headers, json=data)
                elif method == "GET":
                    response = requests.get(url, headers=self.headers, params=params)
                elif method == "PUT":
                    response = requests.put(url, headers=self.headers, json=data)
                elif method == "DELETE":
                    response = requests.delete(url, headers=self.headers, json=data)
                else:
                    raise ValueError(f"Unsupported HTTP method: {method}")

                response.raise_for_status()
                return response.json()
            except requests.exceptions.HTTPError as e:
                if response.status_code == 429: # Too Many Requests (Rate Limiting)
                    retry_after = int(response.headers.get("Retry-After", 5))
                    print(f"Rate limit hit. Retrying after {retry_after} seconds...")
                    time.sleep(retry_after)
                elif 500 <= response.status_code < 600: # Server errors
                    print(f"Server error ({response.status_code}). Retrying in 5 seconds...")
                    time.sleep(5)
                else:
                    print(f"ShipRocket API error: {e}")
                    if response is not None:
                        print(f"Response content: {response.text}")
                    raise
            except requests.exceptions.RequestException as e:
                print(f"Network or other request error: {e}")
                raise
        
        raise Exception("Failed to make ShipRocket API request after multiple retries.")

    def create_shipment(self, order_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Creates a new shipment/order in ShipRocket.
        """
        return self._make_request("POST", "orders/create/adhoc", data=order_data)

    def generate_shipping_label(self, order_id: Union[int, str]) -> Dict[str, Any]:
        """
        Generates a shipping label for a given order ID.
        """
        payload = {"order_id": [order_id]}
        return self._make_request("POST", "orders/print/invoice", data=payload) # This endpoint might be for invoice, need to confirm for label

    def track_shipment(self, shipment_id: Union[int, str]) -> Dict[str, Any]:
        """
        Tracks a shipment using its shipment ID.
        """
        return self._make_request("GET", f"courier/track?shipment_id={shipment_id}")

    def calculate_shipping_rates(self, rate_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculates shipping rates based on provided details.
        """
        return self._make_request("POST", "courier/serviceability", data=rate_data)

    def create_pickup_request(self, pickup_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Creates a pickup request.
        """
        return self._make_request("POST", "orders/create/pickup", data=pickup_data)

    def cancel_order(self, order_id: Union[int, str]) -> Dict[str, Any]:
        """
        Cancels an order in ShipRocket.
        """
        payload = {"ids": [order_id]}
        return self._make_request("POST", "orders/cancel", data=payload)

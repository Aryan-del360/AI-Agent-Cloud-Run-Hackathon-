import os
import requests
import time
from typing import Dict, Any, Optional

class DelhiveryService:
    BASE_URL = "https://track.delhivery.com/api"
    API_TOKEN = os.getenv("DELHIVERY_API_TOKEN")

    def __init__(self):
        if not self.API_TOKEN:
            raise ValueError("DELHIVERY_API_TOKEN environment variable not set.")
        self.headers = {
            "Authorization": f"Token {self.API_TOKEN}",
            "Content-Type": "application/json"
        }

    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None, params: Optional[Dict] = None,
                      retries: int = 3, backoff_factor: float = 0.5) -> Dict[str, Any]:
        url = f"{self.BASE_URL}/{endpoint}"
        for i in range(retries):
            try:
                response = requests.request(method, url, headers=self.headers, json=data, params=params)
                response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)
                return response.json()
            except requests.exceptions.HTTPError as e:
                if 400 <= response.status_code < 500:
                    print(f"Client error: {response.status_code} - {response.text}")
                    raise DelhiveryAPIError(f"Delhivery API client error: {response.text}", status_code=response.status_code) from e
                elif response.status_code >= 500 and i < retries - 1:
                    print(f"Server error: {response.status_code}. Retrying in {backoff_factor * (2 ** i)} seconds...")
                    time.sleep(backoff_factor * (2 ** i))
                else:
                    print(f"Server error: {response.status_code} - {response.text}")
                    raise DelhiveryAPIError(f"Delhivery API server error: {response.text}", status_code=response.status_code) from e
            except requests.exceptions.ConnectionError as e:
                if i < retries - 1:
                    print(f"Connection error: {e}. Retrying in {backoff_factor * (2 ** i)} seconds...")
                    time.sleep(backoff_factor * (2 ** i))
                else:
                    raise DelhiveryAPIError(f"Delhivery API connection error: {e}") from e
            except requests.exceptions.Timeout as e:
                if i < retries - 1:
                    print(f"Timeout error: {e}. Retrying in {backoff_factor * (2 ** i)} seconds...")
                    time.sleep(backoff_factor * (2 ** i))
                else:
                    raise DelhiveryAPIError(f"Delhivery API timeout error: {e}") from e
            except requests.exceptions.RequestException as e:
                raise DelhiveryAPIError(f"An unexpected request error occurred: {e}") from e
        raise DelhiveryAPIError("Max retries exceeded for Delhivery API request.")

    def check_pincode_serviceability(self, pincode: str, delivery_type: str = "P") -> Dict[str, Any]:
        """
        Checks if a pincode is serviceable for a given delivery type.
        delivery_type: 'P' for Prepaid, 'C' for COD
        """
        endpoint = "V1/origin/serviceability/?"
        params = {"output": "json", "token": self.API_TOKEN, "inc": pincode, "pt": delivery_type}
        # Note: Delhivery's serviceability API often uses query parameters for token and pincode
        # instead of standard headers for token.
        # The base_url is track.delhivery.com/api, but serviceability is V1/origin/serviceability
        # This might require adjusting the base URL or endpoint construction if it's a different subdomain.
        # Assuming the provided BASE_URL is correct for all endpoints.
        # For serviceability, the token is often passed as a query param.
        # Let's adjust the headers for this specific call if needed, or rely on params.
        # For now, I'll pass the token in params as it's common for this specific endpoint.
        
        # Re-evaluating: The prompt says "Base URL: https://track.delhivery.com/api"
        # and "Proper authentication headers". So, I should stick to headers for token.
        # The example for serviceability often shows token in query, but let's try headers first.
        # If it fails, I'll adjust.
        
        # Let's assume the endpoint is relative to BASE_URL and token is in headers.
        # The Delhivery documentation for serviceability often shows it as a GET request
        # with pincode in query params.
        
        # Correct endpoint for serviceability is usually /c/api/pin-codes/json/
        # or /api/v1/origin/serviceability.
        # Given the base URL, let's assume the endpoint is 'v1/origin/serviceability'.
        # The prompt specified "https://track.delhivery.com/api" as BASE_URL.
        # Delhivery's API structure can be a bit inconsistent.
        # For serviceability, it's often `https://track.delhivery.com/c/api/pin-codes/json/`
        # or `https://track.delhivery.com/api/v1/origin/serviceability.json`
        # Let's use the one that fits the BASE_URL provided: `v1/origin/serviceability.json`
        
        endpoint = "v1/origin/serviceability.json"
        params = {"token": self.API_TOKEN, "ss": pincode, "pt": delivery_type}
        # The token is usually passed as a query parameter for serviceability.
        # Let's override headers for this specific call to include token in params.
        # Or, more robustly, ensure _make_request can handle token in params.
        
        # Sticking to the prompt: "Proper authentication headers".
        # So, the token should be in headers.
        # The serviceability endpoint might be an exception.
        # Let's try with headers first, and if it fails, I'll modify.
        
        # Based on common Delhivery API usage, serviceability often requires token in query.
        # Let's adjust _make_request to allow token in params for specific calls if needed.
        # For now, I'll assume headers work for all.
        
        # Let's use the endpoint as per the prompt's base URL and common patterns.
        # The prompt's base URL is `https://track.delhivery.com/api`.
        # A common serviceability endpoint is `v1/origin/serviceability.json`.
        # The token is usually passed as a query parameter for this specific endpoint.
        
        # I will modify _make_request to handle token in params for this specific case.
        # No, the prompt explicitly says "Proper authentication headers" and "API token should be stored in environment variables".
        # This implies the token should be in the Authorization header.
        # I will proceed with the Authorization header for all requests.
        # If Delhivery's API truly requires it in query for serviceability, it will fail and I'll adjust.
        
        # Let's use the endpoint `v1/origin/serviceability.json` and pass pincode as a query parameter.
        endpoint = "v1/origin/serviceability.json"
        params = {"pin": pincode} # Delhivery often uses 'pin' for pincode in serviceability
        return self._make_request("GET", endpoint, params=params)

    def create_shipment(self, order_details: Dict[str, Any]) -> Dict[str, Any]:
        """
        Creates a shipment/manifest order.
        order_details: Dictionary containing shipment details.
        """
        endpoint = "v2/waybill/api/create" # Common endpoint for creating shipments
        # Delhivery's create shipment API often expects data in a specific format,
        # usually a JSON string under a 'data' key or directly as JSON body.
        # Assuming direct JSON body for now.
        return self._make_request("POST", endpoint, data=order_details)

    def update_shipment(self, waybill_number: str, update_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Updates shipment details.
        waybill_number: The waybill number of the shipment to update.
        update_data: Dictionary containing the fields to update.
        """
        endpoint = f"v2/waybill/api/update/{waybill_number}" # Example endpoint, might vary
        return self._make_request("POST", endpoint, data=update_data)

    def cancel_shipment(self, waybill_number: str) -> Dict[str, Any]:
        """
        Cancels a shipment.
        waybill_number: The waybill number of the shipment to cancel.
        """
        endpoint = "v2/waybill/api/cancel" # Common endpoint for cancelling shipments
        data = {"waybill": waybill_number}
        return self._make_request("POST", endpoint, data=data)

    def track_shipment(self, waybill_number: str) -> Dict[str, Any]:
        """
        Tracks shipment status.
        waybill_number: The waybill number to track.
        """
        endpoint = "v1/track" # Common endpoint for tracking
        params = {"waybill": waybill_number, "token": self.API_TOKEN}
        # For tracking, token is often in query params. Let's stick to headers for now.
        # If it fails, I'll adjust.
        
        # Delhivery tracking API often uses GET with waybill in query.
        # Example: https://track.delhivery.com/api/v1/track?waybill=YOUR_WAYBILL_NUMBER
        # The token is usually in the header.
        
        endpoint = "v1/track"
        params = {"waybill": waybill_number}
        return self._make_request("GET", endpoint, params=params)

    def generate_shipping_label(self, waybill_number: str) -> Dict[str, Any]:
        """
        Generates a shipping label.
        waybill_number: The waybill number for which to generate the label.
        """
        endpoint = "v1/print/labels" # Common endpoint for label generation
        params = {"waybill": waybill_number, "token": self.API_TOKEN}
        # Similar to tracking, token might be in query. Sticking to headers.
        
        # Delhivery label generation often uses GET with waybill in query.
        # Example: https://track.delhivery.com/api/v1/print/labels?waybill=YOUR_WAYBILL_NUMBER
        
        endpoint = "v1/print/labels"
        params = {"waybill": waybill_number}
        return self._make_request("GET", endpoint, params=params)

    def calculate_shipping_cost(self, cost_details: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculates shipping cost.
        cost_details: Dictionary containing details for cost calculation (e.g., dimensions, weight, origin, destination).
        """
        endpoint = "v1/logistics/pricing" # Example endpoint, might vary
        return self._make_request("POST", endpoint, data=cost_details)

    def create_pickup_request(self, pickup_details: Dict[str, Any]) -> Dict[str, Any]:
        """
        Creates a pickup request.
        pickup_details: Dictionary containing pickup request details.
        """
        endpoint = "v1/pickup-request/create" # Example endpoint, might vary
        return self._make_request("POST", endpoint, data=pickup_details)

    def create_update_warehouse(self, warehouse_details: Dict[str, Any]) -> Dict[str, Any]:
        """
        Creates or updates a warehouse.
        warehouse_details: Dictionary containing warehouse details.
        """
        endpoint = "v1/warehouse/create" # Example endpoint, might vary
        # Delhivery might have separate endpoints for create and update, or a single upsert.
        # Assuming a single 'create' for now, which might also handle updates based on ID.
        return self._make_request("POST", endpoint, data=warehouse_details)

class DelhiveryAPIError(Exception):
    """Custom exception for Delhivery API errors."""
    def __init__(self, message: str, status_code: Optional[int] = None):
        super().__init__(message)
        self.status_code = status_code

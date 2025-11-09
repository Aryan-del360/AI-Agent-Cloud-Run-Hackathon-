from agents.base_agent import BaseAgent

class PaymentValidationAgent(BaseAgent):
    def __init__(self):
        super().__init__("Payment Validation Agent", "Rigorously validate all incoming payment data for correctness, completeness, and adherence to format standards.")

    def perform_task(self, **kwargs):
        payment_request = kwargs.get("payment_request")
        print(f"Performing task: {self.task}")
        
        errors = []
        # Basic validation logic
        if not payment_request.get("customer_id"):
            errors.append("Missing customer_id")
        if not payment_request.get("amount") or payment_request.get("amount") <= 0:
            errors.append("Invalid amount")
        # Add more validation for card details, address, etc.

        if errors:
            return {"status": "INVALID", "errors": errors}
        
        return {"status": "VALID", "validated_data": payment_request}

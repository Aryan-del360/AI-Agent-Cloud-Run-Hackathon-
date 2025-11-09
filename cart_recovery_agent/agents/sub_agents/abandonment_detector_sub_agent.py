from agents.base_agent import BaseAgent

class AbandonmentDetectorSubAgent(BaseAgent):
    def __init__(self):
        super().__init__("Abandonment Detector Sub-Agent", "Monitor shopping sessions and log abandoned carts/orders.")

    def perform_task(self, **kwargs):
        print(f"Performing task: {self.task}")
        # In a real implementation, this would monitor e-commerce platform events.
        # For this example, we'll return a mock list of abandoned carts.
        return [
            {"customer_id": "cust123", "cart_id": "cart001", "items": ["dress1", "dress2", "dress3"], "contact": "whatsapp:1234567890"},
            {"customer_id": "cust456", "cart_id": "cart002", "items": ["mobile_phone"], "contact": "instagram:user456"}
        ]

import random
from agents.base_agent import BaseAgent

class OfferGenerationSubAgent(BaseAgent):
    def __init__(self):
        super().__init__("Offer Generation Sub-Agent", "Generate time-limited discount codes or bundle deals.")

    def perform_task(self, **kwargs):
        cart = kwargs.get("cart")
        print(f"Performing task: {self.task}")
        # In a real implementation, this would have more complex logic based on cart value, etc.
        if "mobile_phone" in cart["items"]:
            return {"type": "bundle", "value": "Free Screen Protector"}
        else:
            discount = random.choice([10, 15, 20])
            return {"type": "discount", "value": f"{discount}% off"}

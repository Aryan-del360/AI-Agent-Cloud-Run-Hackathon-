from agents.base_agent import BaseAgent

class ReminderMessengerSubAgent(BaseAgent):
    def __init__(self):
        super().__init__("Reminder Messenger Sub-Agent", "Send timely, personalized reminders to users to complete their purchase.")

    def perform_task(self, **kwargs):
        cart = kwargs.get("cart")
        offer = kwargs.get("offer")
        print(f"Performing task: {self.task}")
        message = f"You left these items in your cart: {', '.join(cart['items'])}. Still interested?"
        if offer:
            message += f" We can offer you a {offer['type']}: {offer['value']}."
        
        print(f"Sending message to {cart['contact']}: {message}")
        # In a real implementation, this would integrate with messaging APIs.
        return {"status": "sent", "contact": cart['contact']}

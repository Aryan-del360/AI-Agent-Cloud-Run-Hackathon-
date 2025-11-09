from agents.base_agent import BaseAgent
from agents.sub_agents.abandonment_detector_sub_agent import AbandonmentDetectorSubAgent
from agents.sub_agents.reminder_messenger_sub_agent import ReminderMessengerSubAgent
from agents.sub_agents.offer_generation_sub_agent import OfferGenerationSubAgent
from orchestrator.event_bus import EventBus # Import EventBus

class CartRecoveryAgent(BaseAgent):
    def __init__(self, event_bus: EventBus):
        super().__init__("Cart Recovery Agent", "Maximize conversion rates by intelligently identifying abandoned carts/orders and proactively re-engaging customers.")
        self.event_bus = event_bus
        self.abandonment_detector = AbandonmentDetectorSubAgent()
        self.reminder_messenger = ReminderMessengerSubAgent()
        self.offer_generator = OfferGenerationSubAgent()

    def execute(self, cart_data: dict):
        """
        Coordinates with sub-agents to perform cart recovery.
        This method is primarily for direct calls, event handlers will be used for orchestration.
        """
        print(f"Running {self.agent_name} to {self.task}")
        # This execute method might not be directly used if all orchestration is event-driven.
        # For now, it can serve as a direct entry point if needed.
        abandoned_carts = self.abandonment_detector.perform_task(cart_data=cart_data)
        for cart in abandoned_carts:
            offer = self.offer_generator.perform_task(cart=cart)
            self.reminder_messenger.perform_task(cart=cart, offer=offer)

    def detect_abandonment(self, cart_data: dict):
        """
        Event handler for 'cart_abandoned' event. Detects if a cart is abandoned.
        """
        print(f"🛒 Cart Recovery Agent: Detecting abandonment for cart {cart_data.get('cart_id')}")
        # In a real scenario, the sub-agent would perform more complex logic
        is_abandoned = self.abandonment_detector.perform_task(cart_data=cart_data) # Assuming this returns a boolean or processed cart
        if is_abandoned:
            print(f"🛒 Cart Recovery Agent: Cart {cart_data.get('cart_id')} detected as abandoned.")
            self.event_bus.publish("abandonment_detected", cart_data)
        else:
            print(f"🛒 Cart Recovery Agent: Cart {cart_data.get('cart_id')} is not considered abandoned yet.")

    def generate_offer(self, cart_data: dict):
        """
        Event handler for 'abandonment_detected' event. Generates an offer for the abandoned cart.
        """
        print(f"🛒 Cart Recovery Agent: Generating offer for abandoned cart {cart_data.get('cart_id')}")
        offer = self.offer_generator.perform_task(cart=cart_data) # Assuming this returns an offer dict
        print(f"🛒 Cart Recovery Agent: Offer generated: {offer}")
        self.event_bus.publish("offer_generated", {"cart_data": cart_data, "offer": offer})

    def send_reminder(self, data: dict):
        """
        Event handler for 'offer_generated' event. Sends a reminder with the offer.
        """
        cart_data = data.get("cart_data")
        offer = data.get("offer")
        print(f"🛒 Cart Recovery Agent: Sending reminder for cart {cart_data.get('cart_id')} with offer {offer}")
        
        # --- External Messaging API Integration Placeholder ---
        # In a real scenario, this would integrate with an email service, WhatsApp API,
        # or other communication channels to send the reminder.
        # from campaign_manager_agent.utils.api_wrappers import send_whatsapp_message, send_email
        # if cart_data.get("contact_info", {}).get("whatsapp"):
        #     send_whatsapp_message(cart_data["contact_info"]["whatsapp"], f"Don't forget your cart! {offer.get('message')}")
        # elif cart_data.get("contact_info", {}).get("email"):
        #     send_email(cart_data["contact_info"]["email"], "Your Cart Awaits!", f"Here's a special offer: {offer.get('message')}")
        # --- End External Messaging API Integration Placeholder ---

        self.reminder_messenger.perform_task(cart=cart_data, offer=offer) # Simulate sending
        print(f"🛒 Cart Recovery Agent: Reminder sent for cart {cart_data.get('cart_id')}.")
        self.event_bus.publish("cart_recovery_completed", {"cart_id": cart_data.get('cart_id'), "status": "reminder_sent"})

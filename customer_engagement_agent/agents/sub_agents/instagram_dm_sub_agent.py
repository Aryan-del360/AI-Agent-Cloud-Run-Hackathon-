from ..base_agent import BaseAgent

class InstagramDMSubAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.source = "Instagram"

    def execute(self, message_text: str, customer_profile: dict, campaign_context: dict) -> dict:
        """
        Responds to direct messages on Instagram.

        Args:
            message_text: The incoming message text.
            customer_profile: The customer's profile information.
            campaign_context: The context of the current campaign.

        Returns:
            A dictionary containing the tailored reply and any next-step triggers.
        """
        print(f"[{self.source}] Received message: '{message_text}' from {customer_profile.get('name', 'Unknown User')}")

        # Basic intent recognition
        if "buy" in message_text.lower() or "purchase" in message_text.lower():
            reply = "It looks like you're interested in making a purchase. I can help with that!"
            next_step = "product_recommendation"
        elif "product" in message_text.lower() or "catalog" in message_text.lower():
            reply = "We have a wide range of products. What are you looking for?"
            next_step = None
        elif "promotion" in message_text.lower() or "offer" in message_text.lower():
            reply = "We have some great promotions running right now! Check them out here: [Link to promotions]"
            next_step = None
        else:
            reply = "Thanks for reaching out! How can I help you today?"
            next_step = None

        print(f"[{self.source}] Replying: '{reply}'")
        
        return {
            "reply": reply,
            "next_step": next_step
        }

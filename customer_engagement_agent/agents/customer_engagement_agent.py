from agents.base_agent import BaseAgent
from agents.sub_agents.instagram_dm_sub_agent import InstagramDMSubAgent
from agents.sub_agents.whatsapp_chat_sub_agent import WhatsAppChatSubAgent
from orchestrator.event_bus import EventBus # Import EventBus
# The VoiceCallSubAgent is not created yet, so I will comment this out for now.
# from agents.sub_agents.voice_call_sub_agent import VoiceCallSubAgent

class CustomerEngagementAgent(BaseAgent):
    """
    Agent for engaging with customers across multiple channels.
    """
    def __init__(self, event_bus: EventBus):
        self.event_bus = event_bus
        self.instagram_agent = InstagramDMSubAgent()
        self.whatsapp_agent = WhatsAppChatSubAgent()
        # self.voice_agent = VoiceCallSubAgent()

    def execute(self, inquiry: dict) -> dict:
        """
        Routes an inquiry to the appropriate sub-agent based on the channel.
        This method is primarily for direct calls, event handlers will be used for orchestration.

        Args:
            inquiry (dict): A dictionary containing the inquiry details.
                Expected keys:
                - 'channel' (str): 'instagram', 'whatsapp', or 'voice'.
                - 'message' (str): The customer's message.
                - 'customer_profile' (dict): Information about the customer.
                - 'campaign_context' (dict, optional): Context if the inquiry is related to a campaign.

        Returns:
            dict: A dictionary containing the response from the sub-agent.
        """
        channel = inquiry.get('channel')
        response = {}

        if channel == 'instagram':
            print("--- Routing to Instagram DM Sub-Agent ---")
            response = self.instagram_agent.execute(
                message=inquiry['message'],
                customer_profile=inquiry['customer_profile'],
                campaign_context=inquiry.get('campaign_context')
            )
            print("---------------------------------------")
        elif channel == 'whatsapp':
            print("--- Routing to WhatsApp Chat Sub-Agent ---")
            response = self.whatsapp_agent.execute(
                message=inquiry['message'],
                customer_profile=inquiry['customer_profile']
            )
            print("----------------------------------------")
        # elif channel == 'voice':
        #     print("--- Routing to Voice Call Sub-Agent ---")
        #     response = self.voice_agent.execute(
        #         speech_input=inquiry['message'],
        #         customer_history=inquiry['customer_profile']
        #     )
        #     print("-------------------------------------")
        else:
            response = {"error": "Invalid channel specified."}

        return response

    def send_recommendations(self, recommendation_data: dict):
        """
        Event handler for 'products_recommended_for_inquiry' event.
        Sends product recommendations to the customer.
        """
        customer_id = recommendation_data.get("customer_id")
        products = recommendation_data.get("products")
        contact_info = recommendation_data.get("contact_info")

        print(f"🗣️ Customer Engagement Agent: Sending recommendations to customer {customer_id}")
        print(f"   Recommended products: {products}")

        # --- External Messaging API Integration Placeholder ---
        # This would involve sending the recommendations via the customer's preferred channel
        # (e.g., email, WhatsApp, Instagram DM).
        # if contact_info.get("email"):
        #     send_email(contact_info["email"], "Here are some products you might like!", f"Check out these: {', '.join(p['name'] for p in products)}")
        # elif contact_info.get("whatsapp"):
        #     send_whatsapp_message(contact_info["whatsapp"], f"Hey! We found some products for you: {', '.join(p['name'] for p in products)}")
        # --- End External Messaging API Integration Placeholder ---

        print(f"🗣️ Customer Engagement Agent: Recommendations sent to customer {customer_id}.")
        self.event_bus.publish("recommendations_sent", {"customer_id": customer_id, "products": products, "status": "sent"})

    def request_feedback(self, delivery_data: dict):
        """
        Event handler for 'delivery_completed' event. Requests feedback from the customer.
        """
        customer_id = delivery_data.get("customer_id")
        order_id = delivery_data.get("order_id")
        contact_info = delivery_data.get("contact_info")

        print(f"🗣️ Customer Engagement Agent: Requesting feedback for order {order_id} from customer {customer_id}")

        # --- External Messaging API Integration Placeholder ---
        # This would involve sending a feedback request via email, SMS, or in-app notification.
        # if contact_info.get("email"):
        #     send_email(contact_info["email"], f"How was your order {order_id}?", "Please provide your valuable feedback!")
        # elif contact_info.get("sms"):
        #     send_sms(contact_info["sms"], f"Rate your experience with order {order_id}: [link]")
        # --- End External Messaging API Integration Placeholder ---

        print(f"🗣️ Customer Engagement Agent: Feedback request sent for order {order_id}.")
        self.event_bus.publish("feedback_requested", {"customer_id": customer_id, "order_id": order_id, "status": "requested"})

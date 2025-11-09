"""
Main script for the Customer Engagement Agent.
"""

from agents.customer_engagement_agent import CustomerEngagementAgent

def main():
    """
    Main function to run the Customer Engagement Agent.
    """
    # Example usage:
    # Initialize the CustomerEngagementAgent
    engagement_agent = CustomerEngagementAgent(name="Customer Engagement Agent")

    # Simulate an incoming event from Instagram
    instagram_event = {
        "channel": "instagram",
        "data": {
            "message": "Hi, I'm interested in your new watches.",
            "customer_profile": {"username": "watch_lover_123"},
            "campaign_context": {"id": "promo_watches_2025"}
        }
    }
    print("--- Running Instagram DM Sub-Agent ---")
    engagement_agent.run(instagram_event)
    print("-" * 20)

    # Simulate an incoming event from WhatsApp
    whatsapp_event = {
        "channel": "whatsapp",
        "data": {
            "message": "Where is my order #12345?",
            "user_profile": {"phone_number": "+1234567890"},
            "order_info": {"order_id": "12345"}
        }
    }
    print("--- Running WhatsApp Chat Sub-Agent ---")
    engagement_agent.run(whatsapp_event)
    print("-" * 20)

    # Simulate an incoming event for a Voice Call
    voice_call_event = {
        "channel": "voice_call",
        "data": {
            "speech_input": "I would like to know more about your festival offers.",
            "customer_history": {"previous_purchases": 5}
        }
    }
    print("--- Running Voice Call Sub-Agent ---")
    engagement_agent.run(voice_call_event)
    print("-" * 20)

if __name__ == "__main__":
    main()

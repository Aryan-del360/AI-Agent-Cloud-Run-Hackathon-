from ..base_agent import BaseAgent

class StatusUpdateSubAgent(BaseAgent):
    """
    Periodically or event-driven, fetches and pushes shipment status to the customer.
    """
    def execute(self, tracking_info):
        """
        Fetches and pushes shipment status.
        
        Inputs:
            tracking_info (dict): Contains tracking number, delivery agent updates, 
                                  customer contact preferences.
        
        Outputs:
            dict: Status notifications/messages, user dashboard updates, logs.
        """
        print("Executing Status Update Sub-Agent...")
        
        status = tracking_info.get("status")
        customer_preferences = tracking_info.get("customer_preferences", {})
        
        # In a real implementation, this would send a notification 
        # to the customer's preferred channel.
        
        if customer_preferences.get("channel") == "WhatsApp":
            print(f"Sending WhatsApp notification: Your order is {status}.")
        elif customer_preferences.get("channel") == "email":
            print(f"Sending email notification: Your order is {status}.")
        else:
            print(f"Updating dashboard: Your order is {status}.")
            
        return {"status": "Notification sent"}

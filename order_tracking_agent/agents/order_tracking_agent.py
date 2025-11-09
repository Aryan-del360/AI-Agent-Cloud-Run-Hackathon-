from .base_agent import BaseAgent
from .sub_agents.status_update_sub_agent import StatusUpdateSubAgent
from .sub_agents.delivery_confirmation_sub_agent import DeliveryConfirmationSubAgent
from .sub_agents.lost_delayed_sub_agent import LostDelayedSubAgent

class OrderTrackingAgent(BaseAgent):
    """
    Provides customers and business teams with transparent, real-time updates 
    on order shipping status.
    """
    def __init__(self):
        self.status_update_agent = StatusUpdateSubAgent()
        self.delivery_confirmation_agent = DeliveryConfirmationSubAgent()
        self.lost_delayed_agent = LostDelayedSubAgent()

    def execute(self, tracking_info):
        """
        Execute the order tracking process.
        
        Inputs:
            tracking_info (dict): Contains tracking number, delivery agent updates, etc.
        """
        print("Executing Order Tracking Agent...")
        
        # Update status
        self.status_update_agent.execute(tracking_info)
        
        # Check for delivery confirmation
        if tracking_info.get("status") == "Delivered":
            self.delivery_confirmation_agent.execute(tracking_info)
        
        # Check for lost or delayed shipments
        if tracking_info.get("status") in ["Lost", "Delayed"]:
            self.lost_delayed_agent.execute(tracking_info)
            
        print("Order Tracking Agent execution complete.")

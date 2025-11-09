from ..base_agent import BaseAgent

class DeliveryConfirmationSubAgent(BaseAgent):
    """
    Detects “delivered” event in tracking stream, notifies both customer and 
    downstream Feedback or Follow-Up Agents.
    """
    def execute(self, tracking_info):
        """
        Confirms delivery and triggers the next workflow.
        
        Inputs:
            tracking_info (dict): Contains final status event (“Delivered”), 
                                  timestamp, order/receipt info.
        
        Outputs:
            dict: Confirmation messages, next-agent triggers, 
                  satisfaction prompt messages.
        """
        print("Executing Delivery Confirmation Sub-Agent...")
        
        if tracking_info.get("status") == "Delivered":
            print("Order delivered. Notifying customer and triggering feedback agent.")
            # In a real implementation, this would trigger a downstream agent.
            
            return {"status": "Confirmation sent and feedback agent triggered."}
        
        return {"status": "Order not yet delivered."}

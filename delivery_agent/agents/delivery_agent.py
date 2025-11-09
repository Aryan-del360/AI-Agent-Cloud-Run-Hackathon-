from .base_agent import BaseAgent
from .sub_agents.api_connector_sub_agent import APIConnectorSubAgent
from .sub_agents.tracking_sub_agent import TrackingSubAgent
from .sub_agents.exception_sub_agent import ExceptionSubAgent

class DeliveryAgent(BaseAgent):
    """
    Automates coordination with logistics partners to manage shipment initiation,
    tracking, and exception handling.
    """
    def __init__(self):
        self.api_connector = APIConnectorSubAgent()
        self.tracking_agent = TrackingSubAgent()
        self.exception_agent = ExceptionSubAgent()

    def execute(self, order_dispatch_info):
        """
        Execute the delivery process for a given order.
        """
        print("Executing Delivery Agent...")
        
        # 1. Initiate shipment
        shipment_info = self.api_connector.execute(order_dispatch_info)
        
        if shipment_info.get("error"):
            self.exception_agent.execute(shipment_info)
            return
            
        # 2. Track shipment
        tracking_status = self.tracking_agent.execute(shipment_info)
        
        # 3. Handle exceptions during tracking
        if tracking_status.get("error"):
            self.exception_agent.execute(tracking_status)

        print("Delivery Agent execution complete.")


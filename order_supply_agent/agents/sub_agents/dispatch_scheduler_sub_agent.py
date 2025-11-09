from agents.base_agent import BaseAgent
from ...utils.shiprocket_service import ShipRocketService

class DispatchSchedulerSubAgent(BaseAgent):
    """
    Sub-agent responsible for scheduling pickup with logistics/shipping partners.
    """
    def __init__(self, agent_name, task):
        super().__init__(agent_name, task)
        self.shiprocket_service = ShipRocketService()

    def execute(self, dispatch_details: dict) -> dict:
        """
        Schedules dispatch and coordinates pickup using ShipRocket.

        Args:
            dispatch_details (dict): A dictionary containing dispatch details.
                Expected keys:
                - 'order_id' (str)
                - 'courier' (str)
                - 'shipping_preference' (str)
                - 'shipment_data' (dict): Full data required by ShipRocket for creating a shipment.

        Returns:
            dict: A dictionary containing the dispatch confirmation.
        """
        print(f"Scheduling dispatch for order: {dispatch_details['order_id']} using ShipRocket.")
        
        try:
            # Assuming dispatch_details['shipment_data'] contains the full payload for ShipRocket's create_shipment
            shipment_response = self.shiprocket_service.create_shipment(dispatch_details['shipment_data'])
            print(f"ShipRocket shipment creation response: {shipment_response}")
            return {"dispatch_confirmation": shipment_response}
        except Exception as e:
            print(f"Failed to create ShipRocket shipment: {e}")
            raise # Re-raise the exception after logging

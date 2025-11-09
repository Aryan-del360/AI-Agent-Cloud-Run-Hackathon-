from agents.base_agent import BaseAgent
from utils.api_wrappers import notify_warehouse

class WarehouseTriggerSubAgent(BaseAgent):
    """
    Sub-agent responsible for notifying warehouse/fulfillment teams of new paid orders.
    """
    def execute(self, order_details: dict) -> dict:
        """
        Initiates the packing process.

        Args:
            order_details (dict): A dictionary containing the order details.
                Expected keys:
                - 'order_id' (str)
                - 'items' (list)
                - 'customer_address' (str)
                - 'priority_flag' (bool)

        Returns:
            dict: A dictionary containing the status of the notification.
        """
        print(f"Notifying warehouse for order: {order_details['order_id']}")
        status = notify_warehouse(
            order_details['order_id'],
            order_details['items'],
            order_details['customer_address'],
            order_details['priority_flag']
        )
        return {"notification_status": status}

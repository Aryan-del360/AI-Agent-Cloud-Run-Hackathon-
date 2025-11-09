from agents.base_agent import BaseAgent
from utils.api_wrappers import generate_shipping_label

class ProductLabelingSubAgent(BaseAgent):
    """
    Sub-agent responsible for generating shipping and return labels.
    """
    def execute(self, order_details: dict) -> dict:
        """
        Generates shipping labels for the packed order.

        Args:
            order_details (dict): A dictionary containing the order details.
                Expected keys:
                - 'order_id' (str)
                - 'destination' (str)
                - 'courier' (str)

        Returns:
            dict: A dictionary containing the label information.
        """
        print(f"Generating label for order: {order_details['order_id']}")
        label_info = generate_shipping_label(
            order_details['order_id'],
            order_details['destination'],
            order_details['courier']
        )
        return {"label_info": label_info}

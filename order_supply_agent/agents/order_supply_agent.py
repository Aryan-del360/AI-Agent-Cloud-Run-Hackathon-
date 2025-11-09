from agents.base_agent import BaseAgent
from agents.sub_agents.warehouse_trigger_sub_agent import WarehouseTriggerSubAgent
from agents.sub_agents.product_labeling_sub_agent import ProductLabelingSubAgent
from agents.sub_agents.dispatch_scheduler_sub_agent import DispatchSchedulerSubAgent

class OrderSupplyAgent(BaseAgent):
    """
    Agent for managing and automating the process of order fulfillment.
    """
    def __init__(self):
        self.warehouse_trigger_agent = WarehouseTriggerSubAgent()
        self.product_labeling_agent = ProductLabelingSubAgent()
        self.dispatch_scheduler_agent = DispatchSchedulerSubAgent()

    def execute(self, order_data: dict) -> dict:
        """
        Coordinates with sub-agents to manage order fulfillment.

        Args:
            order_data (dict): A dictionary containing the order details.
                Expected keys:
                - 'operation' (str): 'trigger_warehouse', 'generate_label', or 'schedule_dispatch'
                - 'order_details' (dict): Details for the specific operation.

        Returns:
            dict: A dictionary containing the results of the operation.
        """
        operation = order_data.get('operation')
        results = {}

        if operation == 'trigger_warehouse':
            print("--- Coordinating with Warehouse Trigger Sub-Agent ---")
            results = self.warehouse_trigger_agent.execute(order_data['order_details'])
            print("-------------------------------------------------")
        
        elif operation == 'generate_label':
            print("--- Coordinating with Product Labeling Sub-Agent ---")
            results = self.product_labeling_agent.execute(order_data['order_details'])
            print("--------------------------------------------------")

        elif operation == 'schedule_dispatch':
            print("--- Coordinating with Dispatch Scheduler Sub-Agent ---")
            results = self.dispatch_scheduler_agent.execute(order_data['order_details'])
            print("----------------------------------------------------")
        
        else:
            print(f"Invalid operation: {operation}")

        return results

from agents.base_agent import BaseAgent

class SalesAnalyticsSubAgent(BaseAgent):
    """
    Sub-agent responsible for tracking and reporting sales data.
    """
    def execute(self, sales_data: dict) -> dict:
        """
        Analyzes sales data and generates a report.

        Args:
            sales_data (dict): A dictionary containing sales data.
                Expected keys:
                - 'orders' (list)
                - 'revenue' (float)
                - 'customer_acquisition_cost' (float)

        Returns:
            dict: A dictionary containing the sales analysis report.
        """
        print(f"--- Analyzing Sales Data ---")
        print(f"Total Orders: {len(sales_data.get('orders', []))}")
        print(f"Total Revenue: ${sales_data.get('revenue', 0)}")
        print(f"Customer Acquisition Cost: ${sales_data.get('customer_acquisition_cost', 0)}")
        print("-----------------------------")

        # In a real implementation, this would involve more complex analysis
        # and could return a more detailed report.
        report = {
            "total_orders": len(sales_data.get('orders', [])),
            "total_revenue": sales_data.get('revenue', 0),
            "cac": sales_data.get('customer_acquisition_cost', 0),
            "summary": "Sales performance is stable."
        }
        return report

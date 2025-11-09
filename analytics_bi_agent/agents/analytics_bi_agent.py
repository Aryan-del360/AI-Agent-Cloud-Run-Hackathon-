from agents.base_agent import BaseAgent
from agents.sub_agents.sales_analytics_sub_agent import SalesAnalyticsSubAgent
from agents.sub_agents.campaign_analytics_sub_agent import CampaignAnalyticsSubAgent
from agents.sub_agents.inventory_analytics_sub_agent import InventoryAnalyticsSubAgent
# No need to import EventBus directly here, as it's passed to BaseAgent

class AnalyticsBusinessIntelligenceAgent(BaseAgent):
    """
    Agent for aggregating, analyzing, and reporting on business data.
    """
    def __init__(self, event_bus, agent_name):
        super().__init__(event_bus, agent_name)
        self.sales_analytics_agent = SalesAnalyticsSubAgent()
        self.campaign_analytics_agent = CampaignAnalyticsSubAgent()
        self.inventory_analytics_agent = InventoryAnalyticsSubAgent()

    def _register_handlers(self):
        self.event_bus.subscribe("delivery_completed", self.handle_delivery_completed)
        self.event_bus.subscribe("sales_data_available", self.handle_sales_data_available)
        self.event_bus.subscribe("campaign_data_available", self.handle_campaign_data_available)
        self.event_bus.subscribe("inventory_data_available", self.handle_inventory_data_available)

    def handle_delivery_completed(self, delivery_data: dict):
        """
        Event handler for 'delivery_completed' event. Logs delivery data for analytics.
        """
        print(f"📊 Analytics Agent: Received delivery completion data for order {delivery_data.get('order_id')}")
        print(f"   Delivery details: {delivery_data}")
        self._log_delivery_data_to_bigquery(delivery_data)
        self._log_delivery_data_to_firestore(delivery_data)
        self.publish_event("delivery_analytics_logged", {"order_id": delivery_data.get('order_id'), "status": "logged"})

    def handle_sales_data_available(self, sales_data: dict):
        print(f"📊 Analytics Agent: Received sales data for analysis.")
        results = self.sales_analytics_agent.analyze(sales_data)
        self.publish_event("sales_analysis_completed", results)
        self._store_analysis_results_in_bigquery(results, "sales_analysis")

    def handle_campaign_data_available(self, campaign_data: dict):
        print(f"📊 Analytics Agent: Received campaign data for analysis.")
        results = self.campaign_analytics_agent.analyze(campaign_data)
        self.publish_event("campaign_analysis_completed", results)
        self._store_analysis_results_in_bigquery(results, "campaign_analysis")

    def handle_inventory_data_available(self, inventory_data: dict):
        print(f"📊 Analytics Agent: Received inventory data for analysis.")
        results = self.inventory_analytics_agent.analyze(inventory_data)
        self.publish_event("inventory_analysis_completed", results)
        self._store_analysis_results_in_bigquery(results, "inventory_analysis")

    def _log_delivery_data_to_bigquery(self, data: dict):
        print(f"  [STUB] Logging delivery data to BigQuery: {data.get('order_id')}")
        # Placeholder for BigQuery API call
        # client = bigquery.Client()
        # table_id = "your-project.your_dataset.delivery_logs"
        # errors = client.insert_rows_json(table_id, [data])
        # if errors:
        #     print(f"    Error inserting delivery data into BigQuery: {errors}")
        # else:
        #     print("    Delivery data logged to BigQuery.")

    def _log_delivery_data_to_firestore(self, data: dict):
        print(f"  [STUB] Logging delivery data to Firestore: {data.get('order_id')}")
        # Placeholder for Firestore API call
        # db = firestore.Client()
        # doc_ref = db.collection('delivery_events').add(data)
        # print(f"    Delivery data logged to Firestore with ID: {doc_ref.id}")

    def _store_analysis_results_in_bigquery(self, results: dict, analysis_type: str):
        print(f"  [STUB] Storing {analysis_type} results in BigQuery.")
        # Placeholder for BigQuery API call for analysis results
        # client = bigquery.Client()
        # table_id = f"your-project.your_dataset.{analysis_type}_results"
        # errors = client.insert_rows_json(table_id, [results])
        # if errors:
        #     print(f"    Error inserting analysis results into BigQuery: {errors}")
        # else:
        #     print("    Analysis results logged to BigQuery.")


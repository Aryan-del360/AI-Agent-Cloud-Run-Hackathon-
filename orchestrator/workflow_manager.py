from orchestrator.event_bus import EventBus
import time
from orchestrator.agent_orchestrator import *

class WorkflowManager:
    def __init__(self, event_bus: EventBus):
        self.event_bus = event_bus
        # Instantiate all agents to register their handlers with the event bus
        self.customer_inquiry_agent = CustomerInquiryAgent(event_bus)
        self.product_recommendation_agent = ProductRecommendationAgent(event_bus)
        self.cart_recovery_agent = CartRecoveryAgent(event_bus)
        self.payment_processor_agent = PaymentProcessorAgent(event_bus)
        self.delivery_agent = DeliveryAgent(event_bus)
        self.customer_support_agent = CustomerSupportAgent(event_bus)
        self.analytics_bi_agent = AnalyticsBIAgent(event_bus)

    def start_customer_inquiry_workflow(self, inquiry_data: dict):
        print("\n--- Starting Customer Inquiry Workflow ---")
        self.event_bus.publish("customer_inquiry_received", inquiry_data)

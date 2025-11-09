from orchestrator.event_bus import EventBus
from orchestrator.workflow_manager import WorkflowManager

def main():
    event_bus = EventBus()
    workflow_manager = WorkflowManager(event_bus)

    print("\n--- Starting E-commerce Multi-Agent System ---")

    # --- Simulate Workflows ---

    # 1. Simulate a Customer Inquiry Workflow
    workflow_manager.start_customer_inquiry_workflow({
        "id": "inquiry_001",
        "user_id": "user123",
        "text": "I'm looking for a new smartphone with a great camera.",
        "contact_info": {"email": "user123@example.com"},
        "order_id": "ORD_TEST_001", # Added for payment/delivery simulation
        "total_amount": 999.99,      # Added for payment/delivery simulation
        "delivery_address": "123 Main St, Anytown, USA" # Added for delivery simulation
    })

    print("\n--- All simulated workflows initiated ---")

if __name__ == "__main__":
    main()

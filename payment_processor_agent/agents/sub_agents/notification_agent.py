from agents.base_agent import BaseAgent

class NotificationAgent(BaseAgent):
    def __init__(self):
        super().__init__("Notification Agent", "Send appropriate notifications to customers and merchants based on the final transaction status.")

    def perform_task(self, **kwargs):
        final_status = kwargs.get("final_status")
        customer_details = kwargs.get("customer_details")
        print(f"Performing task: {self.task}")
        
        # Mock notification sending
        print(f"Sending notification to customer {customer_details} about transaction status: {final_status}")
        
        return {
            "customer_notification_status": "SENT",
            "merchant_notification_status": "SENT"
        }

from ..base_agent import BaseAgent
from ...utils.whatsapp_service import WhatsAppService

class WhatsAppChatSubAgent(BaseAgent):
    def __init__(self, agent_name, task):
        super().__init__(agent_name, task)
        self.whatsapp_service = WhatsAppService()

    def execute_task(self, inputs):
        # Implementation for handling WhatsApp chat inquiries
        print(f"Executing task with WhatsAppChatSubAgent: {self.task}")

        # Example: Sending a text message using the WhatsAppService
        # In a real scenario, 'to' and 'message' would come from 'inputs'
        test_phone_number = "+15551950595" # This should ideally come from config or inputs
        message_content = f"Hello from WhatsAppChatSubAgent! Your task: {self.task}"
        try:
            self.whatsapp_service.send_text_message(test_phone_number, message_content)
            print(f"Sent message to {test_phone_number}: {message_content}")
        except Exception as e:
            print(f"Failed to send WhatsApp message: {e}")

        # For handling incoming messages, a webhook endpoint would be set up
        # in the main application (e.g., in customer_engagement_agent/main.py)
        # and would call whatsapp_service.handle_webhook_message(request_body)
        # and whatsapp_service.verify_webhook_signature(payload, signature)

        response = self.generate_response(inputs)
        return response

    def generate_response(self, inputs):
        # Use an LLM or rule-based system to generate responses
        return f"Response to WhatsApp message: '{inputs.get('message', 'No message provided')}'"

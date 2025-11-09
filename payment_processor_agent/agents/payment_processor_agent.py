from agents.base_agent import BaseAgent
from agents.sub_agents.payment_validation_agent import PaymentValidationAgent
from agents.sub_agents.fraud_detection_agent import FraudDetectionAgent
from agents.sub_agents.transaction_execution_agent import TransactionExecutionAgent
from agents.sub_agents.notification_agent import NotificationAgent

class PaymentProcessorAgent(BaseAgent):
    def __init__(self):
        super().__init__("Payment Processor Agent", "Ensure secure, efficient, and reliable processing of payments by coordinating specialized sub-agents.")
        self.payment_validator = PaymentValidationAgent()
        self.fraud_detector = FraudDetectionAgent()
        self.transaction_executor = TransactionExecutionAgent()
        self.notifier = NotificationAgent()

    def run(self, payment_request):
        print(f"Running {self.agent_name} to {self.task}")
        
        validation_result = self.payment_validator.perform_task(payment_request=payment_request)
        if validation_result['status'] == 'INVALID':
            print(f"Payment validation failed: {validation_result['errors']}")
            return

        fraud_result = self.fraud_detector.perform_task(validated_data=validation_result['validated_data'])
        if fraud_result['recommendation'] == 'DECLINE':
            print(f"Fraud detection recommends declining the transaction. Score: {fraud_result['fraud_score']}")
            self.notifier.perform_task(final_status='DECLINED', customer_details=payment_request['customer_id'], transaction_details=payment_request)
            return

        if fraud_result['recommendation'] == 'REVIEW_MANUALLY':
            print(f"Fraud detection recommends manual review. Score: {fraud_result['fraud_score']}")
            self.notifier.perform_task(final_status='PENDING_REVIEW', customer_details=payment_request['customer_id'], transaction_details=payment_request)
            return

        execution_result = self.transaction_executor.perform_task(validated_data=validation_result['validated_data'])
        
        final_status = 'UNKNOWN'
        if execution_result['status'] == 'SUCCESS':
            final_status = 'APPROVED'
        elif execution_result['status'] == 'FAILED':
            final_status = 'DECLINED'
        
        print(f"Transaction execution result: {execution_result}")
        self.notifier.perform_task(final_status=final_status, customer_details=payment_request['customer_id'], transaction_details=payment_request)


    def perform_task(self, **kwargs):
        self.run(kwargs.get("payment_request"))

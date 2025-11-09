from agents.base_agent import BaseAgent
import random
import uuid

class TransactionExecutionAgent(BaseAgent):
    def __init__(self):
        super().__init__("Transaction Execution Agent", "Securely communicate with external payment gateways to authorize and capture funds.")

    def perform_task(self, **kwargs):
        validated_data = kwargs.get("validated_data")
        print(f"Performing task: {self.task}")
        
        # Mock transaction execution
        if random.choice([True, False]):
            return {
                "status": "SUCCESS",
                "transaction_id": str(uuid.uuid4()),
                "gateway_response_code": "200_OK",
                "gateway_message": "Transaction successful"
            }
        else:
            return {
                "status": "FAILED",
                "transaction_id": None,
                "gateway_response_code": "400_BAD_REQUEST",
                "gateway_message": "Insufficient funds"
            }

from agents.base_agent import BaseAgent
import random

class FraudDetectionAgent(BaseAgent):
    def __init__(self):
        super().__init__("Fraud Detection Agent", "Assess the risk of a payment transaction being fraudulent.")

    def perform_task(self, **kwargs):
        validated_data = kwargs.get("validated_data")
        print(f"Performing task: {self.task}")
        
        # Mock fraud detection logic
        fraud_score = random.uniform(0, 100)
        
        if fraud_score > 75:
            recommendation = 'DECLINE'
        elif fraud_score > 50:
            recommendation = 'REVIEW_MANUALLY'
        else:
            recommendation = 'APPROVE'
            
        return {
            "status": "LOW_RISK" if recommendation == 'APPROVE' else "HIGH_RISK",
            "fraud_score": fraud_score,
            "recommendation": recommendation
        }

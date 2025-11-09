from agents.payment_processor_agent import PaymentProcessorAgent

def main():
    agent = PaymentProcessorAgent()
    
    # Example scenario: Generate a payment link
    order_details = {"order_id": "order123", "amount": 150.0, "currency": "USD"}
    customer_info = {"name": "John Doe", "email": "john.doe@example.com", "preferred_channel": "email"}
    agent.run(task="generate_payment_link", order_details=order_details, customer_info=customer_info)

    # Example scenario: Process a refund
    transaction_id = "txn_xyz789"
    refund_reason = "Item not delivered"
    agent.run(task="process_refund", transaction_id=transaction_id, refund_reason=refund_reason)


if __name__ == "__main__":
    main()
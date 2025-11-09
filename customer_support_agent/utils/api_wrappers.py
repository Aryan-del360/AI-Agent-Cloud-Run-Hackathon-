import time
import random

def get_faq_answer(query: str, category: str) -> str:
    """
    Simulates fetching an answer from a FAQ database.
    """
    print(f"QUERYING FAQ database for: '{query}' in category '{category}'")
    time.sleep(1)
    if "return" in query.lower():
        return "You can return your item within 30 days of purchase. Please visit our returns portal at [link to returns portal]."
    elif "shipping" in query.lower():
        return "Standard shipping takes 3-5 business days. You can find more details at [link to shipping info]."
    else:
        return "I'm sorry, I don't have an answer for that. Please contact our support team."

def create_support_ticket(issue_description: str, order_history: dict, priority: str) -> str:
    """
    Simulates creating a support ticket in a ticketing system.
    """
    print(f"CREATING support ticket for: '{issue_description}' with priority {priority}")
    time.sleep(1)
    ticket_id = f"TICKET-{random.randint(10000, 99999)}"
    print(f"✅ Ticket created successfully: {ticket_id}")
    return ticket_id

def request_customer_feedback(order_id: str, customer_contact: str) -> bool:
    """
    Simulates sending a feedback request to a customer.
    """
    print(f"SENDING feedback request for order {order_id} to {customer_contact}")
    time.sleep(1)
    print("✅ Feedback request sent.")
    return True

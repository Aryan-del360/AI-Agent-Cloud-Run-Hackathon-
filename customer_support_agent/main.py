import argparse
import json
from agents.customer_support_agent import CustomerSupportAgent

def run_support_agent(support_request: dict):
    """
    Initializes and runs the Customer Support Agent with a given request.
    """
    support_agent = CustomerSupportAgent()
    results = support_agent.execute(support_request)
    
    print("\n🎉 Customer Support Operation Complete! 🎉")
    print(json.dumps(results, indent=4))
    print("\n----------------------------------")

def main():
    """
    Main function to run the Customer Support Agent from the command line.
    """
    parser = argparse.ArgumentParser(description="Customer Support Agent for after-sales support.")
    parser.add_argument(
        '--scenario', 
        type=str, 
        choices=['faq_return', 'complaint_delayed', 'feedback_request'], 
        required=True,
        help="The example usage scenario to run."
    )
    args = parser.parse_args()

    scenarios = {
        "faq_return": {
            "type": "faq",
            "data": {
                "query": "How do I return my dress?",
                "category": "returns",
                "order_context": {"order_id": "ORDER-98765"}
            }
        },
        "complaint_delayed": {
            "type": "complaint",
            "data": {
                "issue_description": "My order has been delayed for 3 days.",
                "order_history": {"order_id": "ORDER-12345", "status": "shipped"},
                "priority": "high"
            }
        },
        "feedback_request": {
            "type": "feedback",
            "data": {
                "order_id": "ORDER-67890",
                "customer_contact": "customer@example.com"
            }
        }
    }

    support_request = scenarios.get(args.scenario)
    
    if support_request:
        print(f"🚀 Running scenario: {args.scenario} 🚀")
        print("----------------------------------")
        run_support_agent(support_request)
    else:
        print("Invalid scenario selected.")

if __name__ == "__main__":
    main()
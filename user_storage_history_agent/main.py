import argparse
import json
from agents.user_storage_history_agent import UserStorageHistoryAgent

def run_storage_agent(user_data: dict):
    """
    Initializes and runs the User Storage & History Agent with given data.
    """
    storage_agent = UserStorageHistoryAgent()
    results = storage_agent.execute(user_data)
    
    print("\n🎉 User Data Operation Complete! 🎉")
    print(json.dumps(results, indent=4))
    print("\n----------------------------------")

def main():
    """
    Main function to run the User Storage & History Agent from the command line.
    """
    parser = argparse.ArgumentParser(description="User Storage & History Agent for managing user data.")
    parser.add_argument(
        '--scenario', 
        type=str, 
        choices=['log_activity', 'manage_profile', 'update_preferences'], 
        required=True,
        help="The example usage scenario to run."
    )
    args = parser.parse_args()

    scenarios = {
        "log_activity": {
            "operation": "log_activity",
            "activity_data": {
                "user_id": "user_123",
                "action_type": "purchase",
                "metadata": {"product_id": "prod_abc", "amount": 99.99},
                "agent_of_origin": "OrderSupplyAgent"
            }
        },
        "manage_profile": {
            "operation": "manage_profile",
            "profile_data": {
                "action": "update",
                "user_id": "user_123",
                "data": {"email": "new.email@example.com"}
            }
        },
        "update_preferences": {
            "operation": "update_preferences",
            "preference_data": {
                "user_id": "user_123",
                "updates": {"interests": ["fashion", "tech"], "segment": "vip"}
            }
        }
    }

    user_data = scenarios.get(args.scenario)
    
    if user_data:
        print(f"🚀 Running scenario: {args.scenario} 🚀")
        print("----------------------------------")
        run_storage_agent(user_data)
    else:
        print("Invalid scenario selected.")

if __name__ == "__main__":
    main()

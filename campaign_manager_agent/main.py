import argparse
import json
from agents.campaign_manager_agent import CampaignManagerAgent

def run_manager(campaign_data: dict):
    """
    Initializes and runs the Campaign Manager Agent with given data.
    """
    manager_agent = CampaignManagerAgent()
    results = manager_agent.execute(campaign_data)
    
    print("\n🎉 Campaign Management Operation Complete! 🎉")
    print(json.dumps(results, indent=4))
    print("\n----------------------------------")

def main():
    """
    Main function to run the Campaign Manager Agent from the command line.
    """
    parser = argparse.ArgumentParser(description="Campaign Manager Agent for Marketing Campaigns")
    parser.add_argument(
        '--scenario', 
        type=str, 
        choices=['schedule_sale', 'ab_test_captions', 'monitor_campaign'], 
        required=True,
        help="The example usage scenario to run."
    )
    args = parser.parse_args()

    # These assets would typically come from the Content Generation Agent
    generated_assets = {
        "summer_sale": {
            "image_url": "https://example.com/images/linen_dresses_1678886400.png",
            "caption": "☀️ Feel the breeze in our new linen dresses. Perfect for summer! ☀️ #SummerFashion #Linen"
        },
        "mobile_captions": [
            {"caption": "Capture every moment with our new smartphone's all-day battery life. #Tech"},
            {"caption": "Power through your day with the new smartphone. Long-lasting battery guaranteed. #Smartphone"}
        ]
    }

    scenarios = {
        "schedule_sale": {
            "operation": "schedule",
            "campaign_plan": {
                "content_assets": generated_assets["summer_sale"],
                "platforms": ["instagram", "facebook"],
                "schedule_time": "Friday at 10am"
            }
        },
        "ab_test_captions": {
            "operation": "ab_test",
            "test_plan": {
                "variants": generated_assets["mobile_captions"],
                "metric_to_track": "clicks"
            }
        },
        "monitor_campaign": {
            "operation": "monitor",
            "monitoring_details": {
                "campaign_id": "campaign_abc_123",
                "business_rules": [
                    {
                        "metric": "spend",
                        "condition": "exceeds",
                        "value": 500,
                        "action": "pause"
                    },
                    {
                        "metric": "ctr",
                        "condition": "less_than",
                        "value": 0.02,
                        "action": "notify"
                    }
                ]
            }
        }
    }

    campaign_data = scenarios.get(args.scenario)
    
    if campaign_data:
        print(f"🚀 Running scenario: {args.scenario} 🚀")
        print("----------------------------------")
        run_manager(campaign_data)
    else:
        print("Invalid scenario selected.")

if __name__ == "__main__":
    main()

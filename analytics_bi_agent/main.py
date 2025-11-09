import argparse
import json
from agents.analytics_bi_agent import AnalyticsBusinessIntelligenceAgent

def run_analyzer(analysis_data: dict):
    """
    Initializes and runs the Analytics/Business Intelligence Agent with given data.
    """
    analyzer_agent = AnalyticsBusinessIntelligenceAgent()
    results = analyzer_agent.execute(analysis_data)
    
    print("\n🎉 Analysis Complete! 🎉")
    print(json.dumps(results, indent=4))
    print("\n----------------------------------")

def main():
    """
    Main function to run the Analytics/BI Agent from the command line.
    """
    parser = argparse.ArgumentParser(description="Analytics/BI Agent for Business Data Analysis")
    parser.add_argument(
        '--scenario', 
        type=str, 
        choices=['sales_analysis', 'campaign_analysis', 'inventory_analysis'], 
        required=True,
        help="The example usage scenario to run."
    )
    args = parser.parse_args()

    scenarios = {
        "sales_analysis": {
            "operation": "sales_analysis",
            "sales_data": {
                "orders": [
                    {"order_id": "1", "amount": 100},
                    {"order_id": "2", "amount": 150}
                ],
                "revenue": 250,
                "customer_acquisition_cost": 50
            }
        },
        "campaign_analysis": {
            "operation": "campaign_analysis",
            "campaign_data": {
                "impressions": 10000,
                "clicks": 500,
                "conversions": 50,
                "roi": 2.5
            }
        },
        "inventory_analysis": {
            "operation": "inventory_analysis",
            "inventory_data": {
                "stock_levels": {"product_a": 100, "product_b": 50},
                "order_velocity": {"product_a": 10, "product_b": 5},
                "supplier_lead_times": {"product_a": 7, "product_b": 14}
            }
        }
    }

    analysis_data = scenarios.get(args.scenario)
    
    if analysis_data:
        print(f"🚀 Running scenario: {args.scenario} 🚀")
        print("----------------------------------")
        run_analyzer(analysis_data)
    else:
        print("Invalid scenario selected.")

if __name__ == "__main__":
    main()

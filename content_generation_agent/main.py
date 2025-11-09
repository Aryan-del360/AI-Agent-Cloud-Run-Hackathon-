import argparse
import json
from agents.content_generation_agent import ContentGenerationAgent

def run_campaign(campaign_brief: dict):
    """
    Initializes and runs the Content Generation Agent with a given campaign brief.
    """
    content_agent = ContentGenerationAgent()
    generated_assets = content_agent.execute(campaign_brief)
    
    print("\n🎉 Campaign Assets Generated! 🎉")
    print(json.dumps(generated_assets, indent=4))
    print("\n----------------------------------")
    print("These assets can now be passed to a Campaign Manager Agent.")

def main():
    """
    Main function to run the Content Generation Agent from the command line.
    """
    parser = argparse.ArgumentParser(description="Content Generation Agent for Marketing Campaigns")
    parser.add_argument(
        '--scenario', 
        type=str, 
        choices=['summer_sale', 'diwali_jewellery', 'smartphone_launch'], 
        required=True,
        help="The example usage scenario to run."
    )
    args = parser.parse_args()

    scenarios = {
        "summer_sale": {
            "product_type": "clothes",
            "goal": "drive sales",
            "audience": "young adults",
            "platforms": ["instagram", "facebook"],
            "product_details": {
                "type": "linen dresses",
                "style": "casual",
                "season": "summer",
                "description": "New linen dresses"
            },
            "campaign_theme": "Summer Sale",
            "creative_instructions": "Use pastel colors, focus on a light and airy feel.",
            "generate_image": True,
            "generate_caption": True,
        },
        "diwali_jewellery": {
            "product_type": "jewellery",
            "goal": "increase brand awareness",
            "audience": "all ages",
            "platforms": ["instagram", "facebook", "youtube"],
            "product_details": {
                "type": "diamond earrings",
                "style": "traditional",
                "description": "Exquisite diamond earrings for Diwali"
            },
            "campaign_theme": "Diwali Celebration",
            "creative_instructions": "Make it festive, with traditional Indian motifs.",
            "generate_video": True,
            "generate_caption": True,
        },
        "smartphone_launch": {
            "product_type": "mobiles",
            "goal": "highlight key features",
            "audience": "tech enthusiasts",
            "platforms": ["website", "twitter"],
            "product_details": {
                "type": "smartphone",
                "price_range": "under ₹20,000",
                "description": "New smartphone under ₹20,000 with great battery life and camera"
            },
            "campaign_theme": "Minimalist Tech Launch",
            "creative_instructions": "Focus on battery life and camera features. Clean and minimal aesthetic.",
            "generate_caption": True,
        }

    }

    campaign_brief = scenarios.get(args.scenario)
    
    if campaign_brief:
        print(f"🚀 Running scenario: {args.scenario} 🚀")
        print("----------------------------------")
        run_campaign(campaign_brief)
    else:
        print("Invalid scenario selected.")

if __name__ == "__main__":
    main()

from agents.base_agent import BaseAgent
from agents.sub_agents.personalization_sub_agent import PersonalizationSubAgent
from agents.sub_agents.trending_product_sub_agent import TrendingProductSubAgent
from agents.sub_agents.bundles_upsell_sub_agent import BundlesUpsellSubAgent
from utils.api_wrappers import ProductRecommendationAPIWrapper

class ProductRecommendationAgent(BaseAgent):
    def __init__(self):
        self.personalization_agent = PersonalizationSubAgent()
        self.trending_agent = TrendingProductSubAgent()
        self.bundles_upsell_agent = BundlesUpsellSubAgent()
        self.api_wrapper = ProductRecommendationAPIWrapper()

    def execute(self, scenario, **kwargs):
        print(f"Product Recommendation Agent: Executing scenario - {scenario}")
        recommendations = []

        if scenario == "personalization":
            customer_id = kwargs.get("customer_id")
            if not customer_id:
                raise ValueError("customer_id is required for personalization scenario")
            customer_data = self.api_wrapper.get_customer_profile(customer_id)
            result = self.personalization_agent.execute(customer_data)
            recommendations.extend(result["recommendations"])
            print(f"Personalized Recommendations: {recommendations} - {result['reasoning']}")

        elif scenario == "trending":
            # In a real scenario, these inputs would come from an Analytics Agent
            analytics_data = kwargs.get("analytics_data", {"sales_spike": ["item_X", "item_Y"]})
            inventory_data = kwargs.get("inventory_data", {"in_stock": ["item_X", "item_Y", "item_Z"]})
            campaign_results = kwargs.get("campaign_results", {"recent_campaign": "success"})
            result = self.trending_agent.execute(analytics_data, inventory_data, campaign_results)
            recommendations.extend(result["recommendations"])
            print(f"Trending Recommendations: {recommendations}")

        elif scenario == "bundles_upsell":
            active_cart = kwargs.get("active_cart", ["product_A"])
            customer_selections = kwargs.get("customer_selections", [])
            past_purchases = kwargs.get("past_purchases", [])
            inventory_for_promotion = kwargs.get("inventory_for_promotion", ["accessory1", "accessory2"])
            result = self.bundles_upsell_agent.execute(active_cart, customer_selections, past_purchases, inventory_for_promotion)
            recommendations.extend(result["recommendations"])
            print(f"Bundles/Upsell Offers: {recommendations}")

        else:
            print("Unknown scenario. No recommendations generated.")

        return {"final_recommendations": recommendations}


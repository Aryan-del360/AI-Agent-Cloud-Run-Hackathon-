from agents.product_recommendation_agent import ProductRecommendationAgent

def main():
    print("Initializing Product Recommendation Agent...")
    agent = ProductRecommendationAgent()

    print("\n--- Scenario 1: Personalization ---")
    personal_recs = agent.execute("personalization", customer_id="customer123")
    print(f"Main received personalized recommendations: {personal_recs['final_recommendations']}")

    print("\n--- Scenario 2: Trending Products ---")
    trending_recs = agent.execute("trending")
    print(f"Main received trending recommendations: {trending_recs['final_recommendations']}")

    print("\n--- Scenario 3: Bundles/Upsell ---")
    bundles_recs = agent.execute("bundles_upsell", active_cart=["smartphone_X"])
    print(f"Main received bundles/upsell recommendations: {bundles_recs['final_recommendations']}")

    print("\n--- Scenario 4: Unknown Scenario ---")
    unknown_recs = agent.execute("unknown_scenario")
    print(f"Main received unknown scenario result: {unknown_recs['final_recommendations']}")

if __name__ == "__main__":
    main()
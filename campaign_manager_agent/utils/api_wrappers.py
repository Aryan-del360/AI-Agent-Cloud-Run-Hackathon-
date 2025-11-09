import time
import random

def schedule_post(platform: str, content: str, schedule_time: str):
    """
    Simulates scheduling a post on a social media platform.
    """
    print(f"SCHEDULING on {platform.upper()}: '{content}' at {schedule_time}")
    time.sleep(1)
    print(f"✅ Post scheduled successfully on {platform.upper()}.")
    return f"schedule_id_{random.randint(1000, 9999)}"

def get_live_metrics(campaign_id: str) -> dict:
    """
    Simulates fetching live performance metrics for a campaign.
    """
    print(f"FETCHING live metrics for campaign {campaign_id}...")
    time.sleep(1)
    metrics = {
        "impressions": random.randint(1000, 10000),
        "clicks": random.randint(100, 1000),
        "ctr": round(random.uniform(0.01, 0.1), 4),
        "conversions": random.randint(1, 50),
        "spend": random.randint(100, 1000)
    }
    print(f"✅ Metrics received: {metrics}")
    return metrics

def run_ab_test(variants: list, metric_to_track: str) -> dict:
    """
    Simulates running an A/B test and returning the winning variant.
    """
    print(f"RUNNING A/B test on {len(variants)} variants, tracking '{metric_to_track}'...")
    time.sleep(3)
    
    results = []
    for i, variant in enumerate(variants):
        results.append({
            "variant_name": f"Variant {i+1}",
            "variant_details": variant,
            metric_to_track: random.randint(100, 1000) 
        })

    winner = max(results, key=lambda x: x[metric_to_track])
    print(f"✅ A/B test complete. Winner is '{winner['variant_name']}'")
    return {
        "test_results": results,
        "winning_variant": winner
    }

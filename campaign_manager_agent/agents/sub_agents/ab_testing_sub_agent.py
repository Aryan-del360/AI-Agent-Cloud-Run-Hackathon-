from agents.base_agent import BaseAgent
from utils.api_wrappers import run_ab_test

class ABTestingSubAgent(BaseAgent):
    """
    Sub-agent responsible for setting up and monitoring A/B tests.
    """
    def execute(self, test_plan: dict) -> dict:
        """
        Sets up and runs an A/B test.

        Args:
            test_plan (dict): A dictionary containing the A/B test plan.
                Expected keys:
                - 'variants' (list of dicts): The variants to test.
                - 'metric_to_track' (str): The performance metric to track.

        Returns:
            dict: A dictionary containing the A/B test results.
        """
        
        variants = test_plan.get('variants', [])
        metric_to_track = test_plan.get('metric_to_track', 'clicks')

        if len(variants) < 2:
            print("A/B testing requires at least two variants.")
            return {}

        test_results = run_ab_test(variants, metric_to_track)
        
        return test_results

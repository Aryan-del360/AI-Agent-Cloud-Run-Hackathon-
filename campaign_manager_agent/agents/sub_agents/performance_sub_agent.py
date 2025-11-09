from agents.base_agent import BaseAgent
from utils.api_wrappers import get_live_metrics

class PerformanceSubAgent(BaseAgent):
    """
    Sub-agent responsible for monitoring campaign performance.
    """
    def execute(self, campaign_id: str, business_rules: list) -> dict:
        """
        Monitors a campaign, aggregates analytics, and applies business rules.

        Args:
            campaign_id (str): The ID of the campaign to monitor.
            business_rules (list of dicts): A list of rules to apply.
                Example rule:
                {
                    "metric": "spend",
                    "condition": "exceeds",
                    "value": 10000,
                    "action": "pause"
                }

        Returns:
            dict: A dictionary containing performance summaries and triggered actions.
        """
        live_metrics = get_live_metrics(campaign_id)
        
        triggered_actions = []
        for rule in business_rules:
            metric = rule.get('metric')
            condition = rule.get('condition')
            value = rule.get('value')
            action = rule.get('action')

            if metric in live_metrics:
                metric_value = live_metrics[metric]
                if self._check_condition(metric_value, condition, value):
                    triggered_actions.append(self._take_action(action, campaign_id, rule))

        return {
            "live_metrics": live_metrics,
            "triggered_actions": triggered_actions
        }

    def _check_condition(self, metric_value, condition, value):
        if condition == "exceeds":
            return metric_value > value
        if condition == "less_than":
            return metric_value < value
        # Add more conditions as needed
        return False

    def _take_action(self, action, campaign_id, rule):
        """
        Simulates taking an action based on a triggered rule.
        """
        action_details = f"ACTION TRIGGERED: For campaign {campaign_id}, action '{action}' due to rule: {rule}"
        print(action_details)
        # In a real system, this would trigger API calls to ad platforms, etc.
        if action == "pause":
            print(f"   -> Simulating pausing campaign {campaign_id}")
        elif action == "boost":
            print(f"   -> Simulating boosting campaign {campaign_id}")
        elif action == "notify":
            print(f"   -> Simulating sending notification for campaign {campaign_id}")
        
        return action_details

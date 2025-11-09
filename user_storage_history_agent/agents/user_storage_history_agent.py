from agents.base_agent import BaseAgent
from agents.sub_agents.activity_logging_sub_agent import ActivityLoggingSubAgent
from agents.sub_agents.profile_management_sub_agent import ProfileManagementSubAgent
from agents.sub_agents.preference_segment_sub_agent import PreferenceSegmentSubAgent

class UserStorageHistoryAgent(BaseAgent):
    """
    Agent for securely storing, organizing, and managing all user data.
    """
    def __init__(self):
        self.activity_logging_agent = ActivityLoggingSubAgent()
        self.profile_management_agent = ProfileManagementSubAgent()
        self.preference_segment_agent = PreferenceSegmentSubAgent()

    def execute(self, user_data: dict) -> dict:
        """
        Coordinates with sub-agents to manage user data.

        Args:
            user_data (dict): A dictionary containing the user data and operation.
                Expected keys:
                - 'operation' (str): 'log_activity', 'manage_profile', or 'update_preferences'
                - 'activity_data' (dict, for 'log_activity')
                - 'profile_data' (dict, for 'manage_profile')
                - 'preference_data' (dict, for 'update_preferences')

        Returns:
            dict: A dictionary containing the results of the operation.
        """
        operation = user_data.get('operation')
        results = {}

        if operation == 'log_activity':
            print("--- Coordinating with Activity Logging Sub-Agent ---")
            results = self.activity_logging_agent.execute(user_data['activity_data'])
            print("----------------------------------------------------")
        
        elif operation == 'manage_profile':
            print("--- Coordinating with Profile Management Sub-Agent ---")
            results = self.profile_management_agent.execute(user_data['profile_data'])
            print("------------------------------------------------------")

        elif operation == 'update_preferences':
            print("--- Coordinating with Preference & Segment Sub-Agent ---")
            results = self.preference_segment_agent.execute(user_data['preference_data'])
            print("--------------------------------------------------------")
        
        else:
            print(f"Invalid operation: {operation}")

        return results

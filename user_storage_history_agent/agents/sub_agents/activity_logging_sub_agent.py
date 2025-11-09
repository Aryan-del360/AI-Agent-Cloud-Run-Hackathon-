from agents.base_agent import BaseAgent
import datetime

class ActivityLoggingSubAgent(BaseAgent):
    """
    Sub-agent responsible for capturing every significant user action.
    """
    def execute(self, activity_data: dict) -> dict:
        """
        Logs user activity.

        Args:
            activity_data (dict): A dictionary containing activity data.
                Expected keys:
                - 'user_id' (str)
                - 'action_type' (str)
                - 'metadata' (dict)
                - 'agent_of_origin' (str)

        Returns:
            dict: A dictionary containing the log confirmation.
        """
        log_entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "user_id": activity_data.get('user_id'),
            "action_type": activity_data.get('action_type'),
            "metadata": activity_data.get('metadata', {}),
            "agent_of_origin": activity_data.get('agent_of_origin')
        }
        
        print(f"--- Logging User Activity ---")
        print(log_entry)
        print("-----------------------------")

        # In a real implementation, this would write to Google Firestore or BigQuery.
        return {"status": "logged", "log_id": "some_unique_id"}

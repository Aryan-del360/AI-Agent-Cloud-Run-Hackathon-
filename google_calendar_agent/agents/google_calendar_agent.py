from agents.base_agent import BaseAgent
from agents.sub_agents.event_creation_scheduling_sub_agent import EventCreationSchedulingSubAgent
from agents.sub_agents.availability_conflict_checker_sub_agent import AvailabilityConflictCheckerSubAgent
from agents.sub_agents.event_reminder_follow_up_sub_agent import EventReminderFollowUpSubAgent

class GoogleCalendarAgent(BaseAgent):
    def __init__(self):
        super().__init__("Google Calendar Agent", "Automate scheduling, management, and reminders of business events.")
        self.event_creation_agent = EventCreationSchedulingSubAgent()
        self.availability_checker_agent = AvailabilityConflictCheckerSubAgent()
        self.reminder_follow_up_agent = EventReminderFollowUpSubAgent()

    def execute_task(self, task: str, details: dict):
        print(f"GoogleCalendarAgent executing task: {task} with details: {details}")
        if task == "create_event":
            return self.event_creation_agent.create_event(details)
        elif task == "check_availability":
            return self.availability_checker_agent.check_availability(details)
        elif task == "send_reminders":
            return self.reminder_follow_up_agent.send_reminders(details)
        elif task == "trigger_follow_up":
            return self.reminder_follow_up_agent.trigger_follow_up(details)
        else:
            return {"status": "error", "message": "Unknown task for Google Calendar Agent"}

if __name__ == "__main__":
    agent = GoogleCalendarAgent()
    # Example Usage Scenarios
    print("\n--- Scenario 1: Create Event ---")
    event_details = {
        "title": "Sales Demo with Customer X",
        "time": "2025-11-15T10:00:00-08:00",
        "description": "Product demonstration for potential client.",
        "participants": ["customer_x@example.com", "sales_rep@example.com"],
        "context": {"product_id": "P123", "customer_id": "C456"}
    }
    agent.execute_task("create_event", event_details)

    print("\n--- Scenario 2: Check Availability ---")
    availability_details = {
        "attendees": ["team_member1@example.com", "team_member2@example.com"],
        "duration_minutes": 60,
        "preferred_time": "2025-11-16T14:00:00-08:00"
    }
    agent.execute_task("check_availability", availability_details)

    print("\n--- Scenario 3: Send Reminders ---")
    reminder_details = {
        "event_id": "event123",
        "notification_channel": "email"
    }
    agent.execute_task("send_reminders", reminder_details)

    print("\n--- Scenario 4: Trigger Follow-up ---")
    follow_up_details = {
        "event_id": "event123",
        "outcome": "successful_demo"
    }
    agent.execute_task("trigger_follow_up", follow_up_details)
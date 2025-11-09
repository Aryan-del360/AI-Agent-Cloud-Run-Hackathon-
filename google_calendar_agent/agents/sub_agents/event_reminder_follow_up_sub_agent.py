
from ..base_agent import BaseAgent

class EventReminderFollowUpSubAgent(BaseAgent):
    def __init__(self):
        super().__init__()

    def send_reminder(self, event):
        """
        Sends a reminder for the given event.
        """
        # In a real implementation, this would integrate with an email or messaging service
        print(f"Sending reminder for event: {event['summary']} at {event['start']['dateTime']}")
        for attendee in event.get('attendees', []):
            print(f" - Notifying {attendee['email']}")

    def trigger_follow_up(self, event):
        """
        Triggers a follow-up workflow after an event.
        """
        print(f"Triggering follow-up for event: {event['summary']}")
        # This could involve sending a thank you email, a survey, etc.

    def run(self, event, action="reminder"):
        """
        Main execution logic for the sub-agent.
        """
        if action == "reminder":
            self.send_reminder(event)
            return "Reminder sent."
        elif action == "follow_up":
            self.trigger_follow_up(event)
            return "Follow-up triggered."
        else:
            return "Invalid action."

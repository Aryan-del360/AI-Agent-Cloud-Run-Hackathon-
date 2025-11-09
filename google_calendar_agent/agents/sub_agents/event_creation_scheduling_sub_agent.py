
from ..base_agent import BaseAgent
from ...utils.api_wrappers import GoogleCalendarWrapper

class EventCreationSchedulingSubAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.calendar_api = GoogleCalendarWrapper()

    def create_event(self, title, description, participants, start_time, end_time):
        """
        Creates a new event in Google Calendar.
        """
        print(f"Creating event: {title}")
        event = self.calendar_api.create_event(
            title=title,
            description=description,
            attendees=participants,
            start_time=start_time,
            end_time=end_time
        )
        print(f"Event created: {event}")
        return event

    def run(self, event_details):
        """
        Main execution logic for the sub-agent.
        """
        return self.create_event(**event_details)

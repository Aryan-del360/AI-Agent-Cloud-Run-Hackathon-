
from ..base_agent import BaseAgent
from ...utils.api_wrappers import GoogleCalendarWrapper

class AvailabilityConflictCheckerSubAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.calendar_api = GoogleCalendarWrapper()

    def check_availability(self, participants, start_time, end_time):
        """
        Checks the availability of participants for a given time slot.
        """
        print(f"Checking availability for {participants} from {start_time} to {end_time}")
        
        conflicts = self.calendar_api.get_conflicts(
            attendees=participants,
            start_time=start_time,
            end_time=end_time
        )

        if conflicts:
            print(f"Conflicts found: {conflicts}")
            # In a real implementation, you would propose new times
            return []
        else:
            print("No conflicts found. Slot is available.")
            return [(start_time, end_time)]

    def run(self, availability_request):
        """
        Main execution logic for the sub-agent.
        """
        return self.check_availability(**availability_request)

from ..base_agent import BaseAgent

class EmailCaptureSubAgent(BaseAgent):
    def __init__(self, agent_name, task):
        super().__init__(agent_name, task)

    def perform_task(self, input_data):
        # Implement email capture logic here
        pass

from agents.base_agent import BaseAgent

class LeadResearchAgent(BaseAgent):
    def __init__(self, name, purpose):
        super().__init__(name, purpose)
        self.sub_agents = []

    def add_sub_agent(self, sub_agent):
        self.sub_agents.append(sub_agent)

    def execute_task(self, input_data):
        # Logic to coordinate with sub-agents
        pass

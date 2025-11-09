from abc import ABC, abstractmethod
from base_agent import BaseAgent as RootBaseAgent

class BaseAgent(RootBaseAgent):
    """
    Abstract base class for all agents, inheriting from the root BaseAgent.
    """
    def __init__(self, event_bus, agent_name):
        super().__init__(event_bus, agent_name)

    @abstractmethod
    def _register_handlers(self):
        """
        Register event handlers for this agent.
        Example: self.event_bus.subscribe("event_type", self.handle_event)
        """
        pass

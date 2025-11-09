from abc import ABC, abstractmethod

class BaseAgent(ABC):
    def __init__(self, event_bus, agent_name):
        self.event_bus = event_bus
        self.agent_name = agent_name
        self._register_handlers()

    @abstractmethod
    def _register_handlers(self):
        """
        Register event handlers for this agent.
        Example: self.event_bus.subscribe("event_type", self.handle_event)
        """
        pass

    def publish_event(self, event_type, data=None):
        print(f"Agent {self.agent_name} publishing event: {event_type}")
        self.event_bus.publish(event_type, data)

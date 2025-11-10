from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseAgent(ABC):
    """A tiny base class for agents in this repo.

    Concrete agents should implement `run_task` and may add helper methods.
    """

    def __init__(self, config: Dict[str, Any] | None = None):
        self.config = config or {}

    @abstractmethod
    def run_task(self, task: str, **kwargs) -> Any:
        """Run a named task. """

    def start(self) -> None:
        """Start the agent main loop (optional in simple scaffolds)."""
        # Default start does nothing; override if needed.
        return None

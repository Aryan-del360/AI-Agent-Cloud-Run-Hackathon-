"""ADK shim for local development and hackathon demonstration.

This file provides a tiny, dependency-free shim that mimics the minimal
interfaces of Google's Agent Development Kit (ADK) so you can demonstrate
agent-to-agent communication and structure during the hackathon without
installing ADK or requiring network access.

Replace this shim with the official ADK imports and wiring when ready.
"""
from typing import Callable, Dict, Any, List
import threading
import queue


class Message:
    def __init__(self, sender: str, receiver: str, payload: Dict[str, Any]):
        self.sender = sender
        self.receiver = receiver
        self.payload = payload


class SimpleAgent:
    """Minimal agent base supporting send/recv via a central router."""

    def __init__(self, name: str, router: "AgentRouter"):
        self.name = name
        self.router = router
        self.inbox = queue.Queue()
        self._running = False
        self._thread = None

    def start(self):
        self._running = True
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join(timeout=1.0)

    def _loop(self):
        while self._running:
            try:
                msg: Message = self.inbox.get(timeout=0.2)
            except Exception:
                continue
            try:
                self.on_message(msg)
            except Exception:
                # swallow exceptions in demo shim
                pass

    def send(self, receiver: str, payload: Dict[str, Any]):
        msg = Message(sender=self.name, receiver=receiver, payload=payload)
        self.router.route(msg)

    def on_message(self, msg: Message):
        """Override in subclasses to handle incoming messages."""
        print(f"[{self.name}] received message from {msg.sender}: {msg.payload}")


class AgentRouter:
    """Simple in-process router to deliver messages between agents."""

    def __init__(self):
        self._agents: Dict[str, SimpleAgent] = {}

    def register(self, agent: SimpleAgent):
        self._agents[agent.name] = agent

    def route(self, msg: Message):
        receiver = self._agents.get(msg.receiver)
        if receiver:
            receiver.inbox.put(msg)
        else:
            print(f"AgentRouter: Unknown receiver '{msg.receiver}' for message from '{msg.sender}'")


def demo_two_agents():
    """Small demo to run two agents and exchange messages."""
    router = AgentRouter()

    class EchoAgent(SimpleAgent):
        def on_message(self, msg: Message):
            super().on_message(msg)
            if msg.payload.get("ping"):
                self.send(msg.sender, {"pong": True, "from": self.name})

    a = EchoAgent("agentA", router)
    b = EchoAgent("agentB", router)
    router.register(a)
    router.register(b)
    a.start()
    b.start()
    a.send("agentB", {"ping": True})

    # let them exchange
    import time
    time.sleep(0.5)
    a.stop()
    b.stop()


if __name__ == "__main__":
    demo_two_agents()

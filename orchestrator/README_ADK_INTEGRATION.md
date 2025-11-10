ADK Integration Notes
=====================

This project contains a lightweight shim (`orchestrator/adk_shim.py`) that
mimics essential ADK functionality for local demos and unit tests. Use this
to produce a fast, reproducible demo for the Cloud Run Hackathon.

When you are ready to use the official Agent Development Kit (ADK):

1. Install ADK according to Google's documentation and replace imports in
   `orchestrator/adk_shim.py` with the ADK equivalents.
2. Replace the `AgentRouter` and `SimpleAgent` usage in `orchestrator/agent_orchestrator.py`
   with ADK agent definitions and message passing.
3. Ensure that agent processes are containerized and deployed to Cloud Run
   services as separate services or as a single service that spawns agents.

Quick demo (no ADK required):

```bash
python orchestrator/adk_shim.py
```

This will run a tiny demo where two agents exchange messages via the shim.

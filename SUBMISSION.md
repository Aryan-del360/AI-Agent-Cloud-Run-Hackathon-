# Devpost Submission Draft

Project name: Multi-Agent Cloud Run Orchestrator

Short description
-----------------

We built a multi-agent e-commerce orchestration platform that runs on Google Cloud Run. Specialized agents handle content generation (Gemini), recommendations, cart recovery, payments, delivery, analytics, and optional YouTube automation. The orchestrator routes events between agents, enabling complex workflows to complete automatically.

What we built
-------------

- Multi-agent architecture with an orchestrator that publishes/subscribes events
- Content generation with Gemini (placeholder in repo; add GEMINI_API_KEY to enable)
- Cloud Run deployment scripts for each agent and a single deploy helper
- ADK shim for local agent-to-agent demos; instructions included to swap in the real ADK

Why it's innovative
-------------------

We demonstrate how autonomous services (agents) can be composed into a robust,
scalable backend using serverless Cloud Run. The separation of concerns and event-driven
flow enables rapid iteration, independent scaling, and easy extension (add new agents).

How we use Cloud Run
--------------------

- Each agent is containerized and deployable as a Cloud Run service.
- Cloud Build (sample `cloudbuild.yaml`) can build and push images to Container Registry.
- The orchestrator and agents can scale independently in response to load.

Try it
------

1. Deploy using `./scripts/deploy_to_cloud_run.sh --project YOUR_PROJECT_ID`.
2. Visit the Cloud Run console to find service URLs and paste them into the Devpost submission "Try it" field.

Demo video script
-----------------

We will record a 2–3 minute video that:
1. States the problem and why multi-agent orchestration is useful (20s).
2. Shows architecture diagram and explains components (30s).
3. Performs a live demo using the deployed Cloud Run services showing a user action and agents collaborating (1m).
4. Call out Cloud Run usage and scaling, and mention future improvements (20–30s).

Links & assets
-------------

- Repo: (link)
- Architecture diagram: `diagrams/architecture.mmd`
- Demo video: (link to uploaded video)

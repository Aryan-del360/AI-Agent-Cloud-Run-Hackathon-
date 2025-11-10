# AI Agent Cloud Run Hackathon

Multi-agent orchestration platform deployed to Google Cloud Run. This repo
contains a set of specialized agents (content generation, recommendations,
cart recovery, payment processing, analytics, YouTube automation, and more)
plus an orchestrator that coordinates workflows.

Why this project
---------------

We built a scalable, modular system of AI-enabled agents that collaborate to
automate e-commerce workflows end-to-end. Agents communicate via an
orchestrator and publish events that other agents subscribe to. The design
shows how to use Cloud Run for serverless scaling, Cloud Build for CI, and
Google AI (Gemini) for content generation.

Demo & Try it
-------------

- Live demo URL: (paste Cloud Run service URL after deploying)
- Demo video: (link to a 2–3 minute walkthrough — add after recording)

Quick start
-----------

1. Authenticate to Google Cloud and set project:

```bash
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
```

2. Enable APIs if not already enabled:

```bash
gcloud services enable cloudrun.googleapis.com cloudbuild.googleapis.com iam.googleapis.com --project YOUR_PROJECT_ID
```

3. Deploy all agents (script added):

```bash
chmod +x ./scripts/deploy_to_cloud_run.sh
./scripts/deploy_to_cloud_run.sh --project YOUR_PROJECT_ID --region us-central1 --allow-unauthenticated
```

Local ADK shim demo
-------------------

If you want a quick local demo without installing Google's ADK, run the shim:

```bash
python orchestrator/adk_shim.py
```

This will start two demo agents that exchange messages and print logs to
stdout. Replace the shim with the real ADK before production.

Files of interest
-----------------

- `orchestrator/agent_orchestrator.py` — core agent wiring and event handlers
- `orchestrator/adk_shim.py` — local ADK shim used for demos and tests
- `scripts/deploy_to_cloud_run.sh` — build & deploy script for Cloud Run
- `diagrams/architecture.mmd` — mermaid architecture diagram for submission
- `DEPLOYMENT.md` — deployment notes and prerequisites
- `SUBMISSION.md` — Devpost submission draft (edit as needed)

Contributing
------------

1. Pick an agent directory (e.g., `content_generation_agent`) and add code.
2. Write unit tests under `tests/` and run with pytest.
3. Use the deploy script to test Cloud Run deployments.

License
-------

This project is licensed under the MIT License — see `LICENSE`.
# Python Multi-Agent Architecture

This repository contains a collection of Python-based agents designed to handle various tasks within an e-commerce or business automation system. Each agent is a self-contained service, capable of running independently or as part of a larger orchestrated workflow.

## Table of Contents

1.  [Prerequisites](#prerequisites)
2.  [Project Structure](#project-structure)
3.  [Installation](#installation)
4.  [Running Agents](#running-agents)
5.  [Dockerization](#dockerization)
6.  [Existing Integrations](#existing-integrations)

---

## 1. Prerequisites

Before you begin, ensure you have the following installed:

*   **Python**: Version 3.9 or higher.
*   **pip**: Python package installer (usually comes with Python).
*   **Docker**: For building and running agents in containers.

## 2. Project Structure

The project is organized into several agent directories, each representing a distinct service.

```
.
├── agent_name_1/
│   ├── main.py                 # Main entry point for the agent
│   ├── agents/                 # Contains agent-specific logic and sub-agents
│   ├── utils/                  # Utility functions and API wrappers
│   ├── requirements.txt        # Python dependencies for this agent
│   └── Dockerfile              # Docker build instructions for this agent
├── agent_name_2/
│   └── ...
├── orchestrator/               # Manages workflows and inter-agent communication
│   ├── agent_orchestrator.py
│   ├── config_service.py
│   ├── event_bus.py
│   ├── google_cloud_utils.py
│   ├── requirements.txt
│   └── workflow_manager.py
├── .env.example                # Example environment variables
├── README.md                   # This file
└── ...                         # Other top-level files (e.g., base_agent.py)
```

Each `agent_name/` directory is an independent Python service.

## 3. Installation

To set up the project:

1.  **Clone the repository**:
    ```bash
    git clone <repository_url>
    cd <repository_directory>
    ```

2.  **Set up Python virtual environments and install dependencies for each agent**:
    Navigate into each agent directory (e.g., `analytics_bi_agent`, `payment_agent`) and install its dependencies.

    ```bash
    cd analytics_bi_agent
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    deactivate
    # Repeat for other agent directories and the orchestrator
    cd ../orchestrator
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    deactivate
    ```
    *Note: Some agents might not have a `requirements.txt` if they have no external dependencies.*

3.  **Configure Environment Variables**:
    Copy `.env.example` to `.env` and fill in the necessary credentials and configurations for various services (e.g., API keys for Stripe, Razorpay, Delhivery, Instagram).

    ```bash
    cp .env.example .env
    # Edit .env with your actual values
    ```

## 4. Running Agents

You can run each agent directly using Python:

```bash
cd path/to/your_agent_directory
python main.py
```
For example:
```bash
cd analytics_bi_agent
python main.py
```

## 5. Dockerization

Each agent directory includes a `Dockerfile` to containerize the service.

To build a Docker image for an agent:

```bash
cd path/to/your_agent_directory
docker build -t your_agent_name:latest .
```
For example:
```bash
cd analytics_bi_agent
docker build -t analytics_bi_agent:latest .
```

To run a Docker container for an agent:

```bash
docker run -d --name your_agent_name_container your_agent_name:latest
```
You might need to pass environment variables to the container using the `-e` flag or a `.env` file with `--env-file`.

## 6. Existing Integrations

The project includes pre-built service integrations for:

*   **Stripe**: For processing payments and generating payment links. (Located in `payment_agent/stripe_service.py`)
*   **Razorpay**: For processing payments and generating payment links. (Located in `payment_agent/razorpay_service.py`)
*   **Delhivery**: For booking couriers and tracking deliveries. (Located in `order_supply_agent/utils/delhivery_service.py`)
*   **Instagram DM API**: A stub for handling Instagram direct messages. (Located in `social_media_agent/utils/instagram_dm_service.py`)
# Deploying agents to Google Cloud Run

This document explains how to deploy the agents in this repository to Google Cloud Run.

Preflight / prerequisites

1. Install the Google Cloud SDK: https://cloud.google.com/sdk/docs/install
2. Authenticate locally and select your project:

```bash
gcloud auth login
gcloud config set project lyrical-shore-477717-t3
```

3. Enable required APIs:

```bash
gcloud services enable cloudrun.googleapis.com cloudbuild.googleapis.com iam.googleapis.com --project lyrical-shore-477717-t3
```

4. Ensure you have permissions to build and deploy (roles: Cloud Run Admin, Storage Admin, Cloud Build Service Account, Service Account User).

Simple deploy (recommended for first run)

From the repository root run:

```bash
chmod +x ./scripts/deploy_to_cloud_run.sh
./scripts/deploy_to_cloud_run.sh --project lyrical-shore-477717-t3 --region us-central1 --allow-unauthenticated
```

Notes
- The script uses `gcloud builds submit` which pushes images to Google Container Registry (gcr.io). If you prefer Artifact Registry, modify the script and image names accordingly.
- Each agent folder must contain a `Dockerfile` at its root. If a folder lacks one, the script will skip it.
- The script currently deploys with the `latest` tag; for production you may want to use immutable tags (git commit SHA).

Next steps / optional

- Create a dedicated service account for Cloud Run services and grant least-privilege roles. Then add `--service-account=...` to the gcloud run deploy command in the script.
- Add Cloud Build triggers for automatic builds on Git push.
- Add health checks and concurrency settings to `gcloud run deploy` flags based on each agent's behavior.

If you want, I can:
- Edit the script to support Artifact Registry and tagged releases.
- Add a `create_service_account.sh` that provisions a service account, sets IAM, and outputs commands to add to the deploy script.
- Show an example `cloudbuild.yaml` for CI.

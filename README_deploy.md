# Deploy README — quick reference

This file contains the main steps to build, push and deploy all agents and the frontend to Cloud Run. It's intended for judges or reproducibility.

1. Prerequisites
   - gcloud CLI installed and authenticated
   - Project set: `gcloud config set project lustrous-strand-473308-n1`
   - Billing enabled on the GCP project

2. Enable APIs (one-time)
```
gcloud services enable run.googleapis.com cloudbuild.googleapis.com containerregistry.googleapis.com iam.googleapis.com serviceusage.googleapis.com --project lustrous-strand-473308-n1
```

3. One-command deploy (from repo root)
```
chmod +x ./scripts/deploy_all_cloudrun.sh
PROJECT=lustrous-strand-473308-n1 REGION=us-central1 ./scripts/deploy_all_cloudrun.sh
```

4. After deploy
   - List services: `gcloud run services list --platform managed --region us-central1 --project lustrous-strand-473308-n1`
   - Use the service URLs in your frontend or for demo curl commands.

Notes
- If builds fail because a folder lacks a Dockerfile, add a Dockerfile or provide a buildpack. The script is non-destructive and will skip missing folders.
- For secrets, use Secret Manager instead of committing .env files.

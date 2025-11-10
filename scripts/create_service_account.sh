#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 PROJECT_ID SERVICE_ACCOUNT_ID"
  echo "Example: $0 my-project deployer-sa"
  exit 1
fi

PROJECT_ID="$1"
SA_ID="$2"
SA_EMAIL="$SA_ID@$PROJECT_ID.iam.gserviceaccount.com"

echo "Creating service account: $SA_EMAIL"
gcloud iam service-accounts create "$SA_ID" --project "$PROJECT_ID" --display-name="Deployment service account"

echo "Granting roles to $SA_EMAIL"
gcloud projects add-iam-policy-binding "$PROJECT_ID" \
  --member="serviceAccount:$SA_EMAIL" \
  --role="roles/run.admin"
gcloud projects add-iam-policy-binding "$PROJECT_ID" \
  --member="serviceAccount:$SA_EMAIL" \
  --role="roles/storage.admin"
gcloud projects add-iam-policy-binding "$PROJECT_ID" \
  --member="serviceAccount:$SA_EMAIL" \
  --role="roles/cloudbuild.builds.editor"

echo "Created and bound roles for $SA_EMAIL"
echo "You can use this service account in Cloud Run deploys with --service-account=$SA_EMAIL"

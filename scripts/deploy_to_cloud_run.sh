#!/usr/bin/env bash
set -euo pipefail

# deploy_to_cloud_run.sh
# A safer, configurable wrapper to build and deploy all agents to Cloud Run.
#
# Usage:
#   ./scripts/deploy_to_cloud_run.sh --project PROJECT_ID [--region REGION] [--allow-unauthenticated]
#
# This script does NOT perform gcloud auth for you. Run `gcloud auth login` and
# `gcloud config set project PROJECT_ID` before executing it.

PROJECT_ID=""
REGION="us-central1"
ALLOW_UNAUTH=false

print_usage() {
  cat <<EOF
Usage: $0 --project PROJECT_ID [--region REGION] [--allow-unauthenticated]

Builds Docker images for each agent, pushes to Google Container Registry (gcr.io)
and deploys each image to Cloud Run (managed).

Prerequisites (run locally):
  - gcloud CLI installed and authenticated: gcloud auth login
  - Set project: gcloud config set project PROJECT_ID
  - Enable APIs: Cloud Run, Cloud Build, Cloud Resource Manager, IAM

EOF
}

DRY_RUN=false
while [[ $# -gt 0 ]]; do
  case "$1" in
    --project)
      PROJECT_ID="$2"
      shift 2
      ;;
    --region)
      REGION="$2"
      shift 2
      ;;
    --allow-unauthenticated)
      ALLOW_UNAUTH=true
      shift
      ;;
    --dry-run)
      DRY_RUN=true
      shift
      ;;
    -h|--help)
      print_usage
      exit 0
      ;;
    *)
      echo "Unknown arg: $1"
      print_usage
      exit 1
      ;;
  esac
done

if [[ -z "$PROJECT_ID" ]]; then
  echo "Error: --project PROJECT_ID is required"
  print_usage
  exit 1
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
echo "Root dir: $ROOT_DIR"
echo "Project: $PROJECT_ID  Region: $REGION  Allow unauthenticated: $ALLOW_UNAUTH"
if [[ "$DRY_RUN" == true ]]; then
  echo "DRY RUN mode: no gcloud builds or deploys will be executed; commands will be printed only."
fi

# Minimal checks
if ! command -v gcloud >/dev/null 2>&1; then
  echo "gcloud CLI not found. Install the Google Cloud SDK: https://cloud.google.com/sdk/docs/install"
  exit 1
fi

echo "Verifying required APIs (may take a moment)..."
if [[ "${SKIP_API_CHECK:-false}" == "true" ]]; then
  echo "SKIP_API_CHECK=true set — skipping API enable/verify step."
else
  # Try to enable the core APIs; if the active account lacks permission this may fail.
  gcloud services enable cloudrun.googleapis.com cloudbuild.googleapis.com iam.googleapis.com --project "$PROJECT_ID"
fi

# Agents list: if you add/remove agents, update here or maintain the list at repo root
AGENTS=(
  "analytics_bi_agent"
  "campaign_manager_agent"
  "cart_recovery_agent"
  "content_generation_agent"
  "customer_engagement_agent"
  "customer_support_agent"
  "delivery_agent"
  "google_calendar_agent"
  "lead_research_agent"
  "order_supply_agent"
  "order_tracking_agent"
  "payment_agent"
  "payment_processor_agent"
  "product_recommendation_agent"
  "social_media_agent"
  "user_storage_history_agent"
)

for agent_dir in "${AGENTS[@]}"; do
  agent_name=$(basename "$agent_dir")
  echo "----------------------------------------------------"
  echo "Deploying agent: $agent_name"
  agent_path="$ROOT_DIR/$agent_dir"

  if [[ ! -d "$agent_path" ]]; then
    echo "Warning: agent directory not found: $agent_path  (skipping)"
    continue
  fi

  pushd "$agent_path" >/dev/null

  # If the agent has a Dockerfile at root, we use it; otherwise skip
  if [[ ! -f Dockerfile ]]; then
    echo "No Dockerfile in $agent_path; skipping build for $agent_name"
    popd >/dev/null
    continue
  fi

  image=gcr.io/${PROJECT_ID}/${agent_name}:latest
  echo "Building and submitting image for $agent_name -> $image"
  if [[ "$DRY_RUN" == true ]]; then
    echo "DRY RUN: gcloud builds submit --tag \"$image\" --project \"$PROJECT_ID\" (would run in non-dry-run)"
  else
    gcloud builds submit --tag "$image" --project "$PROJECT_ID"
  fi

  # sanitize service name: Cloud Run service names cannot contain underscores
  sanitized_name=$(echo "$agent_name" | tr '_' '-')
  echo "Deploying to Cloud Run: $agent_name (service name: $sanitized_name)"
  deploy_cmd=(gcloud run deploy "$sanitized_name" --image="$image" --platform=managed --region="$REGION" --project="$PROJECT_ID")
  if [[ "$ALLOW_UNAUTH" == true ]]; then
    deploy_cmd+=(--allow-unauthenticated)
  fi

  if [[ "$DRY_RUN" == true ]]; then
    echo "DRY RUN: ${deploy_cmd[*]}"
  else
    "${deploy_cmd[@]}"
  fi

  popd >/dev/null
done

echo "----------------------------------------------------"
echo "All done. Verify services in Cloud Run console: https://console.cloud.google.com/run?project=$PROJECT_ID"

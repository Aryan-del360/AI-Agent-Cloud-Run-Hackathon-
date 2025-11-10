#!/bin/bash

# Exit immediately if a command exits with a non-zero status.
set -e

PROJECT_ID="lyrical-shore-477717-t3"
ROOT_DIR="/Users/muditsharma/Downloads/untitled folder"

# List of agent directories to deploy
# Exclude 'orchestrator' as it's a different component, and '.venv'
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

echo "Starting deployment of all agents to Google Cloud Run for project: $PROJECT_ID"

for AGENT_DIR in "${AGENTS[@]}"; do
    AGENT_NAME=$(basename "$AGENT_DIR")
    AGENT_PATH="$ROOT_DIR/$AGENT_DIR"

    echo "----------------------------------------------------"
    echo "Deploying agent: $AGENT_NAME"
    echo "Navigating to: $AGENT_PATH"
    cd "$AGENT_PATH" || { echo "Error: Could not change directory to $AGENT_PATH"; exit 1; }

    echo "Building Docker image for $AGENT_NAME and pushing to Container Registry..."
    gcloud builds submit --tag gcr.io/"$PROJECT_ID"/"$AGENT_NAME" || { echo "Error: Docker build failed for $AGENT_NAME"; exit 1; }

    echo "Deploying $AGENT_NAME to Cloud Run..."
    gcloud run deploy "$AGENT_NAME" \
        --image=gcr.io/"$PROJECT_ID"/"$AGENT_NAME" \
        --platform managed \
        --allow-unauthenticated \
        --project "$PROJECT_ID" \
        --region us-central1 || { echo "Error: Cloud Run deployment failed for $AGENT_NAME"; exit 1; }

    echo "Successfully deployed $AGENT_NAME."
    echo "Returning to root directory: $ROOT_DIR"
    cd "$ROOT_DIR" || { echo "Error: Could not change directory to $ROOT_DIR"; exit 1; }
done

echo "----------------------------------------------------"
echo "All agents deployment process completed."
echo "Please check your Google Cloud Console for deployment status."

#!/usr/bin/env bash
set -euo pipefail

PROJECT="${PROJECT:-lustrous-strand-473308-n1}"
REGION="${REGION:-us-central1}"
GCR="gcr.io/$PROJECT"
ALLOW_UNAUTH="--allow-unauthenticated"

declare -A AGENTS=(
  ["analytics_bi_agent"]="analytics-bi-agent"
  ["campaign_manager_agent"]="campaign-manager-agent"
  ["cart_recovery_agent"]="cart-recovery-agent"
  ["content_generation_agent"]="content-generation-agent"
  ["customer_engagement_agent"]="customer-engagement-agent"
  ["customer_support_agent"]="customer-support-agent"
  ["delivery_agent"]="delivery-agent"
  ["google_calendar_agent"]="google-calendar-agent"
  ["lead_research_agent"]="lead-research-agent"
  ["nano_banana_agent"]="nano-banana-agent"
  ["order_supply_agent"]="order-supply-agent"
  ["order_tracking_agent"]="order-tracking-agent"
  ["payment_agent"]="payment-agent"
  ["payment_processor_agent"]="payment-processor-agent"
  ["product_recommendation_agent"]="product-recommendation-agent"
  ["social_media_agent"]="social-media-agent"
  ["youtube_agent"]="youtube-agent"
  ["user_storage_history_agent"]="user-storage-history-agent"
  ["orchestrator"]="orchestrator"
)

echo "Project: $PROJECT"
echo "Region: $REGION"

for folder in "${!AGENTS[@]}"; do
  servicename="${AGENTS[$folder]}"
  echo
  echo "=== Building & Deploying: $folder -> $servicename ==="
  if [ ! -d "$folder" ]; then
    echo "Warning: folder '$folder' not found in repo root — skipping"
    continue
  fi

  echo "Building image for $folder..."
  gcloud builds submit --tag "$GCR/$servicename:latest" "./$folder" --project "$PROJECT" --region "$REGION"

  echo "Deploying Cloud Run service $servicename..."
  gcloud run deploy "$servicename" \
    --image "$GCR/$servicename:latest" \
    --platform managed \
    --region "$REGION" \
    --project "$PROJECT" \
    $ALLOW_UNAUTH \
    --quiet

  url=$(gcloud run services describe "$servicename" --region="$REGION" --project="$PROJECT" --format='value(status.url)')
  echo "Deployed $servicename -> $url"
done

echo "All deploys finished."

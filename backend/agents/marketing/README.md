Marketing category

This folder contains pointer (.link) files that reference agent folders in the repository root. This is intentionally non-destructive: the real agent code remains at the repository root so existing build and deploy scripts continue to work.

To migrate agent code physically into this folder:
1. Move the agent directory here (git mv ../social_media_agent ./)
2. Update any scripts (deploy scripts, Dockerfile paths) that referenced the old location.

Files:
- `social_media_agent.link` -> points to the original folder
- `campaign_manager_agent.link` -> points to the original folder
- `product_recommendation_agent.link` -> points to the original folder

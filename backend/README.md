Backend folder with categorized AI agents

This `backend/agents/` directory contains subfolders for categories and .link files that reference the real agent folders in the repository root.

Why this is non-destructive
- Many existing scripts (deploy, Dockerfile contexts, Cloud Build configs) expect agents at the repository root. Moving folders would require updating many paths.
- To make the project easier to browse and for future migrations, we provide these category pointers and a small `agent_index.py` that outputs a JSON map.

How to migrate fully (if you want):
1. Pick a category (for example `backend/agents/marketing`).
2. Run `git mv ../social_media_agent backend/agents/marketing/` (adjust path) from the repo root.
3. Update any scripts that referenced the old paths (for example `scripts/deploy_to_cloud_run.sh`).

If you want, I can perform the physical move and update deploy scripts for you — say the word and I will do it, but note this will touch many files and CI.

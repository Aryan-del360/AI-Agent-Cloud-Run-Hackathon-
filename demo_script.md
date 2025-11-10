# Demo recording script and checklist

Goal: A 2–3 minute demo for Devpost showcasing the multi-agent flow and Cloud Run deployment.

Recording checklist
- [ ] Cloud Run services deployed and public URLs noted
- [ ] Architecture diagram visible (open `diagrams/architecture.mmd` rendered)
- [ ] Test scenario prepared (sample user action and expected agent outputs)

Script outline
1. (10s) Opening: "Hi — this is Multi-Agent Cloud Run Orchestrator. We automate X for e-commerce."
2. (30s) Architecture: show diagram, explain orchestrator and two agents used in demo.
3. (60s) Live demo: Trigger a user action (e.g., submit inquiry or abandon cart), show Cloud Run logs or UI calling the orchestrator, and highlight agents' outputs (recommendation created, cart recovery email, payment flow).
4. (20s) Cloud details: "All services run on Cloud Run; we use Cloud Build for images and Gemini for content generation."
5. (10s) Closing: where to find the repo and try-it link.

Recording tips
- Use a terminal with large font for log visibility.
- Keep each step short and practice once before recording.
- Upload video to YouTube (unlisted or public) and paste link into Devpost submission.

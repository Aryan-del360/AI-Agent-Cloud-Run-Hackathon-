# AI Agents Frontend

This Next.js app is a starter UI for a multi-agent cloud-native ecommerce/campaign platform.

Features:
- Chat UI connecting to Chat/History agent
- Campaign Creator for generating marketing assets
- Social Media Hub to post campaigns
- Product Gallery with try-on integration
- Checkout flow and Admin Dashboard

Quick start
1. Copy `.env.example` -> `.env.local` and update `NEXT_PUBLIC_API_BASE_URL` to point to your Cloud Run root URL.
2. Install deps:
   npm install
3. Run dev:
   npm run dev

Notes
- The frontend calls backend Cloud Run services. Configure CORS on the backend (examples included in docs).
- For production deploy: Vercel is recommended (easy), Cloud Run also works for SSR or static export.

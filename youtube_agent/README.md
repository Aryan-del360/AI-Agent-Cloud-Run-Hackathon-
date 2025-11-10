# YouTube Automation Agent

This folder contains a scaffold for a YouTube automation agent.

Purpose:
- Provide a base agent class and a YouTube-specific agent
- Provide a small API wrapper placeholder for the YouTube Data API
- Include tests for non-network logic so CI can validate the scaffold

Notes:
- This scaffold does NOT perform real YouTube uploads until you implement the
  `YouTubeAPIWrapper` using the Google API client and provide credentials.
- See `youtube_agent/utils/api_wrappers.py` for implementation notes.

How to use (quick):

1. Install dependencies (see `requirements.txt`).
2. Run `python youtube_agent/main.py --generate "topic or prompt"` to produce a sample title.

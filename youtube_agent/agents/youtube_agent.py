from .base_agent import BaseAgent
from typing import Dict, Any
from ..utils.api_wrappers import YouTubeAPIWrapper
import re


class YouTubeAgent(BaseAgent):
    """Simple YouTube automation agent scaffold.

    - `generate_title` shows a deterministic, testable helper for generating a title.
    - `upload_video` is a thin wrapper around `YouTubeAPIWrapper` and intentionally
      raises NotImplementedError until the API wrapper is implemented and credentials
      are provided.
    """

    def __init__(self, config: Dict[str, Any] | None = None):
        super().__init__(config)
        self.api = YouTubeAPIWrapper(config=config or {})

    def generate_title(self, prompt: str) -> str:
        """Generate a short, click-friendly title from a prompt.

        This function keeps logic simple and deterministic so tests can validate it.
        """
        if not prompt or not prompt.strip():
            return "Untitled Video"
        # Keep only alphanumerics and spaces, collapse whitespace
        cleaned = re.sub(r"[^0-9A-Za-z ]+", "", prompt)
        cleaned = re.sub(r"\s+", " ", cleaned).strip()
        # Truncate to 60 chars for safety
        if len(cleaned) > 60:
            cleaned = cleaned[:57].rstrip() + "..."
        # Title-case (simple)
        return cleaned.title()

    def upload_video(self, file_path: str, metadata: Dict[str, Any]) -> Dict[str, Any]:
        """Upload a video using the API wrapper.

        The real implementation must be added to `YouTubeAPIWrapper.upload_video`.
        """
        return self.api.upload_video(file_path, metadata)

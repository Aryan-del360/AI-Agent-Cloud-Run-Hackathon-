import pytest
from youtube_agent.agents.youtube_agent import YouTubeAgent
from youtube_agent.utils.api_wrappers import YouTubeAPIWrapper


def test_generate_title_basic():
    agent = YouTubeAgent()
    title = agent.generate_title("my cool project: how to cook pasta!!")
    assert isinstance(title, str)
    assert "Pasta" in title or "Pasta".lower() in title.lower()


def test_generate_title_empty():
    agent = YouTubeAgent()
    assert agent.generate_title("") == "Untitled Video"


def test_api_wrapper_stub_upload():
    api = YouTubeAPIWrapper()
    res = api.upload_video("/tmp/video.mp4", {"title": "t"})
    assert res["status"] == "stubbed"
    assert res["file"] == "/tmp/video.mp4"

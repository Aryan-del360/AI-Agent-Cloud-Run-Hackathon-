"""Entry point for the YouTube automation agent scaffold.

This lightweight CLI supports generating a sample title (no network) and
demonstrates how to call the `YouTubeAgent` class.
"""
import argparse
from agents.youtube_agent import YouTubeAgent


def main():
    parser = argparse.ArgumentParser(description="YouTube Agent CLI (scaffold)")
    parser.add_argument("--generate", "-g", help="Generate a title from prompt")
    args = parser.parse_args()

    agent = YouTubeAgent()

    if args.generate:
        title = agent.generate_title(args.generate)
        print(title)
    else:
        print("YouTube Agent scaffold. Use --generate 'prompt' to test title generation.")


if __name__ == "__main__":
    main()

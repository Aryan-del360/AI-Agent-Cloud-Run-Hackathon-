#!/usr/bin/env python3
import os
import subprocess
import threading
import time
import sys
from flask import Flask, jsonify

PORT = int(os.environ.get("PORT", "8080"))
AGENT_CMD = os.environ.get("AGENT_CMD", "python main.py")

def start_agent():
    try:
        proc = subprocess.Popen(AGENT_CMD, shell=True)
        return proc
    except Exception:
        return None

app = Flask(__name__)

@app.route("/")
def root():
    return jsonify({"status": "ok", "agent_cmd": AGENT_CMD})

@app.route("/health")
def health():
    return "OK", 200

def run_server():
    app.run(host="0.0.0.0", port=PORT)

if __name__ == '__main__':
    proc = start_agent()
    t = threading.Thread(target=run_server, daemon=True)
    t.start()
    try:
        # Keep running; if agent process exits we'll still serve health
        while True:
            time.sleep(3600)
    except KeyboardInterrupt:
        if proc:
            try:
                proc.terminate()
            except Exception:
                pass
        sys.exit(0)

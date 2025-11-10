"""Backend agents index

This script reads the .link files inside backend/agents/* and produces a JSON map
of categories -> [agent_name -> path].

It intentionally does not move or change any agent. Use this to drive simple CI, a dashboard,
or as a migration helper when you decide to physically relocate agent folders.
"""
import os
import json

ROOT = os.path.dirname(__file__)
CATEGORIES_DIR = ROOT

result = {}
for cat in os.listdir(CATEGORIES_DIR):
    catpath = os.path.join(CATEGORIES_DIR, cat)
    if not os.path.isdir(catpath):
        continue
    agents = []
    for entry in os.listdir(catpath):
        if entry.endswith('.link'):
            agent_name = entry.replace('.link', '')
            with open(os.path.join(catpath, entry), 'r') as f:
                target = f.read().strip()
            agents.append({'name': agent_name, 'path': os.path.normpath(os.path.join(catpath, target))})
    if agents:
        result[cat] = agents

print(json.dumps(result, indent=2))

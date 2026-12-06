# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 15, 15.6 Orchestration: many agents, one task
# https://github.com/Sangkrit-org/buddhived

import json
import ollama

MODEL = "qwen3:8b"


def worker(task: str, role: str) -> str:
    """A worker with a separate context: sees only its own task, returns only the result."""
    r = ollama.chat(model=MODEL, think=False, messages=[
        {"role": "system", "content": role},
        {"role": "user", "content": task}])
    return r.message.content


def manager(goal: str) -> str:
    r = ollama.chat(model=MODEL, think=False, format="json", messages=[{"role": "user", "content":
        f"Goal: {goal}\nDivide this into at most 3 independent sub-tasks. Return only JSON: "
        '{"tasks": ["...", "..."]}'}])
    subtasks = json.loads(r.message.content)["tasks"][:3]
    results = [worker(t, "You are a careful assistant. Give a short, factual answer.")
               for t in subtasks]
    combined = "\n\n".join(f"Sub-task: {t}\nResult: {res}" for t, res in zip(subtasks, results))
    return worker(f"Goal: {goal}\n\n{combined}\n\nCombine these into one complete answer.",
                  "You are an editor.")


print(manager("A one-week preparation plan for a grocery shop for Diwali"))

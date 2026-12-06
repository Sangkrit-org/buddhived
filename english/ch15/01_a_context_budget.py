# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 15, 15.3 A context budget
# https://github.com/Sangkrit-org/buddhived

import ollama

MODEL = "qwen3:8b"
LIMIT = 6000                       # token budget for the history


def estimate_tokens(text: str) -> int:
    return len(text) // 4 + 1      # a rough estimate for English; for an exact count use a tokenizer (6.2)


def manage_history(messages: list[dict]) -> list[dict]:
    """Summarise older exchanges, keep the last six exactly as they are."""
    total = sum(estimate_tokens(m["content"]) for m in messages)
    if total <= LIMIT or len(messages) <= 7:
        return messages
    system, old, recent = messages[0], messages[1:-6], messages[-6:]
    text = "\n".join(f"{m['role']}: {m['content']}" for m in old)
    r = ollama.chat(model=MODEL, think=False, messages=[{"role": "user", "content":
        "Summarise this conversation in 10 lines. Be sure to keep every decision, number, name and "
        "unfinished task:\n\n" + text}])
    summary = {"role": "user", "content": "[Summary of the earlier conversation]\n" + r.message.content}
    return [system, summary] + recent

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 15, Worked example
# https://github.com/Sangkrit-org/buddhived

def build_context(question: str, child: str, messages: list[dict],
                  chunks: list[dict], facts: dict) -> list[dict]:
    rules = ("You are the school's parent assistant. Answer only from the given context; "
             "decisions on fee waivers or admission belong to the office; send them with hand_to_human.")
    child_facts = "\n".join(f"- {k}: {v}" for k, v in facts.get(child, {}).items())
    found = meaning_search(question, chunks, k=3)                   # 8.3
    passages = "\n\n".join(f"[{i + 1}] ({c['source']}) {c['text']}" for i, (_, c) in enumerate(found))
    system = {"role": "system", "content":
              f"{rules}\n\nThis child's facts:\n{child_facts}\n\nRelevant passages:\n{passages}"}
    history = manage_history([system] + messages[-20:])            # 15.3
    return history + [{"role": "user", "content": question}]

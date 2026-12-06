# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 8, 8.7 Agentic RAG and graph RAG
# https://github.com/Sangkrit-org/buddhived

import json


def agentic_answer(question: str, chunks: list[dict], model="qwen3:8b", max_searches: int = 3) -> str:
    """The model decides by itself what to search for, and when to stop."""
    found = {}
    query = question
    for _ in range(max_searches):                            # a limit on searches
        for _, c in meaning_search(query, chunks, k=3):       # the meaning search of 8.3
            found[c["text"]] = c
        context = "\n".join(f"- ({c['source']}) {t}" for t, c in found.items())
        r = ollama.chat(model=model, think=False, format="json", messages=[{
            "role": "user",
            "content": f"Question: {question}\nFound so far:\n{context}\n\n"
                       'If the information is complete, return {"complete": true}, '
                       'otherwise return {"complete": false, "next_search": "..."}.'}])
        decision = json.loads(r.message.content)
        if decision.get("complete"):
            break
        query = decision.get("next_search", question)
    return answer(question, list(found.values()))             # 8.5: an answer with sources

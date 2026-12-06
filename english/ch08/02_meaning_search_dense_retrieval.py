# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 8, 8.3 Meaning search (dense retrieval)
# https://github.com/Sangkrit-org/buddhived

import json
import numpy as np
import ollama

EMBED = "bge-m3"


def build_index(chunks: list[dict], file="index.json"):
    """chunks: [{"source": "home.txt", "text": "..."}]"""
    vecs = ollama.embed(model=EMBED, input=[c["text"] for c in chunks]).embeddings
    for c, v in zip(chunks, vecs):
        c["vec"] = v
    with open(file, "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False)


def meaning_search(question: str, chunks: list[dict], k: int = 5) -> list[tuple[float, dict]]:
    A = np.array([c["vec"] for c in chunks])
    q = np.array(ollama.embed(model=EMBED, input=question).embeddings[0])
    s = A @ q / (np.linalg.norm(A, axis=1) * np.linalg.norm(q))
    return [(float(s[i]), chunks[i]) for i in np.argsort(-s)[:k]]

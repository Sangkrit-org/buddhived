# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 8, 8.3 अर्थ-खोज (dense retrieval)
# https://github.com/Sangkrit-org/buddhived

import json
import numpy as np
import ollama

EMBED = "bge-m3"


def suchkank_banao(ansh: list[dict], file="suchkank.json"):
    """ansh: [{"srot": "ghar.txt", "paath": "..."}]"""
    ank = ollama.embed(model=EMBED, input=[a["paath"] for a in ansh]).embeddings
    for a, v in zip(ansh, ank):
        a["ank"] = v
    with open(file, "w", encoding="utf-8") as f:
        json.dump(ansh, f, ensure_ascii=False)


def arth_khoj(prashn: str, ansh: list[dict], k: int = 5) -> list[tuple[float, dict]]:
    A = np.array([a["ank"] for a in ansh])
    q = np.array(ollama.embed(model=EMBED, input=prashn).embeddings[0])
    s = A @ q / (np.linalg.norm(A, axis=1) * np.linalg.norm(q))
    return [(float(s[i]), ansh[i]) for i in np.argsort(-s)[:k]]

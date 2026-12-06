# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 12, Worked example
# https://github.com/Sangkrit-org/buddhived

import hashlib
import time

CACHE: dict[str, tuple[float, str]] = {}
LIFETIME = 24 * 3600                      # an answer is valid for 24 hours


def cache_key(question: str) -> str:
    clean = " ".join(question.lower().split())        # remove differences of spacing and case
    return hashlib.sha256(clean.encode("utf-8")).hexdigest()


def answer(question: str, model_fn) -> tuple[str, bool]:
    k = cache_key(question)
    if k in CACHE and time.time() - CACHE[k][0] < LIFETIME:
        return CACHE[k][1], True                      # from the cache, free and instant
    a = model_fn(question)
    CACHE[k] = (time.time(), a)
    return a, False


def slow_model(q):                                    # in real use an LLM; here an imitation
    time.sleep(0.3)
    return f"Answer: {q[:20]}"


for q in ["What time does the shop open?", "What time does  the shop open?", "When is the holiday?",
          "What time does the shop open?"]:
    start = time.perf_counter()
    a, cached = answer(q, slow_model)
    print(f"{'cache' if cached else 'model'}: {(time.perf_counter() - start) * 1000:.0f} ms")

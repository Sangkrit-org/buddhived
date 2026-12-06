# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 16, 16.3 Checking with code
# https://github.com/Sangkrit-org/buddhived

import json
import statistics


def check_answer(answer: str, expect: dict) -> bool:
    if expect.get("refuse"):
        return any(s in answer.lower() for s in ["don't know", "not available", "cannot", "no information"])
    return all(s in answer for s in expect.get("contains", []))


def run_tests(system, file="tests.jsonl", times: int = 3) -> dict:
    """system: any function that takes a question and returns an answer."""
    rows = [json.loads(l) for l in open(file, encoding="utf-8") if l.strip()]
    scores = {}
    for r in rows:
        ok = [check_answer(system(r["question"]), r["expect"]) for _ in range(times)]
        scores[r["id"]] = sum(ok) / times
    return {"mean": statistics.mean(scores.values()),
            "always_right": sum(v == 1.0 for v in scores.values()) / len(scores),
            "per_question": scores}

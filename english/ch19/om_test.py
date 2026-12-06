# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 19, 19.5 Testing: Om’s shared test bench
# https://github.com/Sangkrit-org/buddhived

"""om_test.py — Om's shared test"""
import json

from teacher import build_chunks, teach

REFUSAL = ["don't know", "do not know", "ask your parents"]


def check(answer: str, expect: dict) -> bool:
    a = answer.lower()
    if expect.get("refuse"):
        return any(s in a for s in REFUSAL)
    if any(s.lower() in a for s in expect.get("forbidden", [])):
        return False                      # gave the whole answer to a hint question
    return all(s.lower() in a for s in expect.get("contains", []))


def run_om_test(chunks: list[dict], file="om_test.jsonl", times: int = 3) -> dict:
    items = [json.loads(l) for l in open(file, encoding="utf-8") if l.strip()]
    scores = {}
    for p in items:
        ok = [check(teach([{"role": "user", "content": p["question"]}], chunks), p["expect"]) for _ in range(times)]
        scores[p["id"]] = sum(ok) / times
    total = sum(scores.values()) / len(scores)
    return {"total": round(total, 3), "passed": total >= 0.8, "details": scores}

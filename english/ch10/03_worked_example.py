# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 10, Worked example
# https://github.com/Sangkrit-org/buddhived

import csv
import io
import json
import random

raw_csv = """article,summary
"The municipal corporation started a new garbage-van service from Monday, which will come to every ward in the morning.","The municipality's new garbage-van service will come to every ward each morning from Monday."
"This year the farmers' fair had 40 stalls and training on organic manure was also held.","The farmers' fair had 40 stalls; training on organic manure was also held."
"A science exhibition was held at the school, in which 120 students took part.","120 students took part in the science exhibition."
"Because of the rain, the arrival of vegetables at the market fell and prices rose.","Rain cut vegetable arrivals at the market, and prices rose."
"""
SYSTEM = "You write a simple one- or two-line summary of a news item."

rows = list(csv.DictReader(io.StringIO(raw_csv)))
random.seed(0)
random.shuffle(rows)
n_test = max(1, len(rows) // 10)
for name, part in [("test.jsonl", rows[:n_test]), ("train.jsonl", rows[n_test:])]:
    with open(name, "w", encoding="utf-8") as f:
        for r in part:
            example = {"messages": [{"role": "system", "content": SYSTEM},
                                    {"role": "user", "content": r["article"].strip()},
                                    {"role": "assistant", "content": r["summary"].strip()}]}
            f.write(json.dumps(example, ensure_ascii=False) + "\n")
    print(name, len(part), "examples")

first = json.loads(open("train.jsonl", encoding="utf-8").readline())
assert [m["role"] for m in first["messages"]] == ["system", "user", "assistant"]
print("structure is correct")

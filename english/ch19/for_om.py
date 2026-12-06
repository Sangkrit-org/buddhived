# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 19, 19.3 “For Om”: knowledge sheets, questions and answers, and dialogues
# https://github.com/Sangkrit-org/buddhived

"""for_om.py — checking 'For Om' files"""
import json
import re
import sys

REQUIRED = {"knowledge": ["text"], "qa": ["question", "answer"], "dialogue": ["student", "teacher"]}
PRIVATE = [
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "email"),
    (re.compile(r"(?<!\d)[6-9]\d{9}(?!\d)"), "mobile"),
    (re.compile(r"(?<!\d)\d{4}\s?\d{4}\s?\d{4}(?!\d)"), "Aadhaar-like number"),
]


def check(file: str) -> list[str]:
    errors = []
    for n, line in enumerate(open(file, encoding="utf-8"), 1):
        if not line.strip():
            continue
        try:
            x = json.loads(line)
        except json.JSONDecodeError:
            errors.append(f"line {n}: JSON not valid")
            continue
        kind = x.get("type")
        if kind not in REQUIRED:
            errors.append(f"line {n}: unknown type {kind!r}")
            continue
        for k in REQUIRED[kind] + ["source"]:
            if not str(x.get(k, "")).strip():
                errors.append(f"line {n}: '{k}' is empty")
        text = " ".join(str(v) for v in x.values())
        for rule, name in PRIVATE:
            if rule.search(text):
                errors.append(f"line {n}: possible private information ({name})")
    return errors


if __name__ == "__main__":
    errors = check(sys.argv[1])
    print("\n".join(errors) if errors else "All is well.")

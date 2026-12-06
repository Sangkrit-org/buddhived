# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 17, 17.3 Designing rewards, and their dangers
# https://github.com/Sangkrit-org/buddhived

import re


def extract_answer(text: str):
    m = re.findall(r"<answer>\s*(-?\d+(?:\.\d+)?)\s*</answer>", text)
    return float(m[0]) if len(m) == 1 else None      # exactly one answer, otherwise invalid


def correct_answer_reward(completions, target, **kwargs) -> list[float]:
    """1 for the correct number, otherwise 0."""
    scores = []
    for c, t in zip(completions, target):
        a = extract_answer(c[0]["content"])
        scores.append(1.0 if a is not None and abs(a - float(t)) < 1e-6 else 0.0)
    return scores


def format_reward(completions, **kwargs) -> list[float]:
    """A small reward for the <reasoning>…</reasoning><answer>…</answer> structure."""
    pattern = re.compile(r"^<reasoning>[^<]+</reasoning>\s*<answer>[^<]+</answer>\s*$")
    return [0.2 if pattern.match(c[0]["content"]) else 0.0 for c in completions]

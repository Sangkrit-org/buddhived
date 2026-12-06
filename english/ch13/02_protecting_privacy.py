# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 13, 13.3 Protecting privacy
# https://github.com/Sangkrit-org/buddhived

import re

RULES = [
    (re.compile(r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)"), "[phone]"),
    (re.compile(r"(?<!\d)\d{4}\s?\d{4}\s?\d{4}(?!\d)"), "[12-digit-number]"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "[email]"),
]


def mask_private(text: str) -> str:
    for rule, replacement in RULES:
        text = rule.sub(replacement, text)
    return text


print(mask_private("Ram's phone is +91 9876543210, email ram@example.com, number 1234 5678 9012."))

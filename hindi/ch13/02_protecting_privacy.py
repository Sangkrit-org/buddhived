# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 13, 13.3 निजता की रक्षा
# https://github.com/Sangkrit-org/buddhived

import re

NIYAM = [
    (re.compile(r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)"), "[फ़ोन]"),
    (re.compile(r"(?<!\d)\d{4}\s?\d{4}\s?\d{4}(?!\d)"), "[12-अङ्कीय-सङ्ख्या]"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "[ईमेल]"),
]


def chhupao(paath: str) -> str:
    for niyam, badla in NIYAM:
        paath = niyam.sub(badla, paath)
    return paath


print(chhupao("राम का फ़ोन +91 9876543210, ईमेल ram@example.com, सङ्ख्या 1234 5678 9012 है।"))

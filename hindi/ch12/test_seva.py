# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 12, 12.6 निगरानी और परीक्षा
# https://github.com/Sangkrit-org/buddhived

# test_seva.py — हर बदलाव पर चलने वाली गुणवत्ता-जाँच
PARIKSHA = [("अभी क्लिक करें इनाम जीतें", True), ("कल सुबह बैठक है", False),
            ("मुफ्त रिचार्ज लिङ्क", True), ("दूध लेते आना", False)]


def sahi_anupat(janch_fn) -> float:
    return sum(janch_fn(p) == ans for p, ans in PARIKSHA) / len(PARIKSHA)


def test_gunvatta():
    def nakli(p):                      # असली में: app के model से जाँच
        return any(w in p for w in ["क्लिक", "इनाम", "मुफ्त"])
    assert sahi_anupat(nakli) >= 0.75


test_gunvatta()
print("गुणवत्ता-जाँच पास")

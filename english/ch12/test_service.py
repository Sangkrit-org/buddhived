# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 12, 12.6 Monitoring and testing
# https://github.com/Sangkrit-org/buddhived

# test_service.py: a quality check that runs on every change
TESTS = [("click now and win a prize", True), ("meeting tomorrow morning", False),
         ("free recharge link", True), ("bring milk", False)]


def accuracy(check_fn) -> float:
    return sum(check_fn(t) == ans for t, ans in TESTS) / len(TESTS)


def test_quality():
    def fake(t):                      # in real use: check with the app's model
        return any(w in t for w in ["click", "prize", "free"])
    assert accuracy(fake) >= 0.75


test_quality()
print("quality check passed")

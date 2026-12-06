# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 1, 1.11 Algorithms and Big-O: how fast?
# https://github.com/Sangkrit-org/buddhived

def has_repeat_slow(items):          # O(n²): compare every pair
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                return True
    return False


def has_repeat_fast(items):          # O(n): a set in one pass
    return len(set(items)) != len(items)

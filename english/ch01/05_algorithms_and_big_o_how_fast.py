# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 1, 1.11 Algorithms and Big-O: how fast?
# https://github.com/Sangkrit-org/buddhived

import bisect
import time

numbers = list(range(0, 2_000_000, 2))       # a million even numbers, in order
target = 1_999_998

t = time.perf_counter()
found = target in numbers                     # O(n): one by one
t1 = time.perf_counter() - t

t = time.perf_counter()
i = bisect.bisect_left(numbers, target)       # O(log n): halving each time
found2 = i < len(numbers) and numbers[i] == target
t2 = time.perf_counter() - t

print(f"linear: {t1 * 1000:.2f} ms, binary: {t2 * 1000:.4f} ms")

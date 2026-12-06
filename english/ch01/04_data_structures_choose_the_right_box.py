# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 1, 1.10 Data structures: choose the right box
# https://github.com/Sangkrit-org/buddhived

from collections import deque

customers = ["Rama", "Sunil", "Rama", "Ayesha"]
unique = set(customers)                  # {'Rama', 'Sunil', 'Ayesha'}
print("Rama" in unique)                  # searching a set is instant

prices = {"rice": 52, "dal": 110}         # direct access by name
print(prices["dal"])

queue = deque(["first", "second"])        # the shop queue
queue.append("third")                     # join at the back
print(queue.popleft())                    # leave from the front: first

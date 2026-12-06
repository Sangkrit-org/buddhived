# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 1, 1.12 The terminal: the programmer’s workshop
# https://github.com/Sangkrit-org/buddhived

# add.py: run from the terminal:  python add.py 12 30 8
import os
import sys

numbers = [float(x) for x in sys.argv[1:]]
print("Sum:", sum(numbers))

# set the key in the terminal first:  export MY_KEY=...   (Windows: $env:MY_KEY="...")
key = os.environ.get("MY_KEY")
print("Key found" if key else "Key not found")

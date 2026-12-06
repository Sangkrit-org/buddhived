# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 2, Worked example
# https://github.com/Sangkrit-org/buddhived

import numpy as np

month = np.arange(1, 7)                                 # June to November
bill = np.array([1980, 2150, 2010, 1720, 1480, 1350])   # rupees

# straight line: bill = w * month + b  (NumPy's ready-made least squares)
w, b = np.polyfit(month, bill, 1)
print(f"slope w = {w:.0f} rupees per month, b = {b:.0f}")
print("estimate for December (7):", round(w * 7 + b), "rupees")

error = bill - (w * month + b)
print("average error:", round(np.abs(error).mean()), "rupees")

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 3, 3.4 Charts
# https://github.com/Sangkrit-org/buddhived

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

months = pd.Series([6950, 7300, 7400], index=["2026-09", "2026-10", "2026-11"])
ax = months.plot(kind="bar", title="Monthly expenses (Rs)")
ax.set_ylabel("Rs")
plt.tight_layout()
plt.savefig("monthly_expenses.png")
print("chart saved")

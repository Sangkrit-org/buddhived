# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 13, 13.2 Measuring bias
# https://github.com/Sangkrit-org/buddhived

import pandas as pd

# results of a loan-advice model (made up for the example)
df = pd.DataFrame({
    "group": ["village"] * 6 + ["city"] * 6,
    "truth": [1, 1, 1, 0, 0, 1,  1, 1, 0, 0, 1, 1],    # actually able to repay?
    "pred":  [1, 0, 0, 0, 0, 1,  1, 1, 0, 0, 1, 1],    # what the model said
})
for name, g in df.groupby("group"):
    able = g[g["truth"] == 1]
    recall = (able["pred"] == 1).mean()
    print(f"{name}: approval rate {g['pred'].mean():.2f}, approved among the able {recall:.2f}")

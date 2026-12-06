# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 3, 3.2 Pandas basics
# https://github.com/Sangkrit-org/buddhived

import pandas as pd

df = pd.DataFrame({
    "date": ["2026-09-03", "2026-09-10", "2026-09-15", "2026-10-02", "2026-10-11",
             "2026-10-15", "2026-11-01", "2026-11-09", "2026-11-15"],
    "item": ["ration", "electricity", "milk", "ration", "electricity", "milk",
             "ration", "electricity", "milk"],
    "amount": [3900, 1250, 1800, 4100, 1400, 1800, 4200, 1350, 1850],
})
df["date"] = pd.to_datetime(df["date"])
df["month"] = df["date"].dt.strftime("%Y-%m")

print(df.head(3))
print("Total:", df["amount"].sum())
print(df.groupby("month")["amount"].sum())
print(df[df["item"] == "electricity"]["amount"].mean())     # average electricity

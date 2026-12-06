# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 3, Worked example
# https://github.com/Sangkrit-org/buddhived

import pandas as pd

deposits = pd.DataFrame({
    "member": ["Sita", "Gita", "Radha", "Sita", "Gita", "Sita", "Gita", "Radha"],
    "month": ["September", "September", "September", "October", "October",
              "November", "November", "November"],
    "amount": [200, 200, 200, 200, 150, 200, 200, 200],
})
table = deposits.pivot_table(index="member", columns="month", values="amount", aggfunc="sum")
table = table[["September", "October", "November"]]
print(table)

due = table.isna() | (table < 200)
for m, mo in zip(*due.to_numpy().nonzero()):
    print(f"Check: {table.index[m]}, {table.columns[mo]}")
print("Total savings:", int(deposits["amount"].sum()), "rupees")

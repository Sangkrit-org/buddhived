# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 3, 3.2 Pandas की बुनियाद
# https://github.com/Sangkrit-org/buddhived

import pandas as pd

df = pd.DataFrame({
    "तिथि": ["2026-09-03", "2026-09-10", "2026-09-15", "2026-10-02", "2026-10-11",
             "2026-10-15", "2026-11-01", "2026-11-09", "2026-11-15"],
    "मद": ["राशन", "बिजली", "दूध", "राशन", "बिजली", "दूध", "राशन", "बिजली", "दूध"],
    "रकम": [3900, 1250, 1800, 4100, 1400, 1800, 4200, 1350, 1850],
})
df["तिथि"] = pd.to_datetime(df["तिथि"])
df["महीना"] = df["तिथि"].dt.strftime("%Y-%m")

print(df.head(3))
print("कुल:", df["रकम"].sum())
print(df.groupby("महीना")["रकम"].sum())
print(df[df["मद"] == "बिजली"]["रकम"].mean())        # बिजली का औसत

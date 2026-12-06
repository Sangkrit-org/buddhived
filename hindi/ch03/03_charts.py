# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 3, 3.4 चार्ट
# https://github.com/Sangkrit-org/buddhived

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

mahine = pd.Series([6950, 7300, 7400], index=["2026-09", "2026-10", "2026-11"])
ax = mahine.plot(kind="bar", title="Monthly expenses (Rs)")
ax.set_ylabel("Rs")
plt.tight_layout()
plt.savefig("mahine_ka_kharch.png")
print("चार्ट सहेजा")

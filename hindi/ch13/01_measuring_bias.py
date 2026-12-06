# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 13, 13.2 पक्षपात नापना
# https://github.com/Sangkrit-org/buddhived

import pandas as pd

# किसी ऋण-सलाह मॉडल के परिणाम (उदाहरण के लिए बनाए गए)
df = pd.DataFrame({
    "samooh":  ["गाँव"] * 6 + ["शहर"] * 6,
    "sach":    [1, 1, 1, 0, 0, 1,  1, 1, 0, 0, 1, 1],    # वास्तव में चुकाने योग्य?
    "anuman":  [1, 0, 0, 0, 0, 1,  1, 1, 0, 0, 1, 1],    # मॉडल ने क्या कहा
})
for naam, g in df.groupby("samooh"):
    yogya = g[g["sach"] == 1]
    recall = (yogya["anuman"] == 1).mean()
    print(f"{naam}: स्वीकृति दर {g['anuman'].mean():.2f}, योग्य लोगों में से स्वीकृत {recall:.2f}")

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 3, 3.3 गन्दे डेटा की सफ़ाई
# https://github.com/Sangkrit-org/buddhived

import numpy as np
import pandas as pd

kaccha = pd.DataFrame({
    "नाम": ["सीता", "राम", "राम", "लव", None],
    "उम्र": ["34", "36", "36", "abc", "12"],
    "शहर": [" लखनऊ", "लखनऊ ", "लखनऊ ", "कानपुर", "कानपुर"],
})
saaf = (kaccha
        .drop_duplicates()                       # दोहराई पङ्क्ति हटाओ
        .dropna(subset=["नाम"])                  # नाम के बिना पङ्क्ति हटाओ
        .assign(उम्र=lambda d: pd.to_numeric(d["उम्र"], errors="coerce"),
                शहर=lambda d: d["शहर"].str.strip()))
print(saaf)
print("खाली उम्र:", saaf["उम्र"].isna().sum())     # 'abc' अब NaN है

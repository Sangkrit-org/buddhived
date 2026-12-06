# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 3, 3.3 Cleaning dirty data
# https://github.com/Sangkrit-org/buddhived

import numpy as np
import pandas as pd

raw = pd.DataFrame({
    "name": ["Sita", "Ram", "Ram", "Luv", None],
    "age": ["34", "36", "36", "abc", "12"],
    "city": [" Lucknow", "Lucknow ", "Lucknow ", "Kanpur", "Kanpur"],
})
clean = (raw
         .drop_duplicates()                      # remove the repeated row
         .dropna(subset=["name"])                # remove the row without a name
         .assign(age=lambda d: pd.to_numeric(d["age"], errors="coerce"),
                 city=lambda d: d["city"].str.strip()))
print(clean)
print("empty ages:", clean["age"].isna().sum())  # 'abc' is now NaN

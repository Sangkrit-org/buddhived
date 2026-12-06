# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 4, Worked example
# https://github.com/Sangkrit-org/buddhived

import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(7)
n = 400
rain = rng.uniform(400, 1200, n)            # mm
fertiliser = rng.uniform(0, 150, n)         # kg per acre
# a rule made up for the example: both too little and too much rain cause harm
yield_ = (14 + 14 * np.exp(-((rain - 850) / 250) ** 2)
          + 0.08 * fertiliser - 0.0004 * fertiliser ** 2 + rng.normal(0, 0.8, n))

X = np.column_stack([rain, fertiliser])
X_tr, X_te, y_tr, y_te = train_test_split(X, yield_, test_size=0.25, random_state=0)
model = RandomForestRegressor(n_estimators=200, random_state=0).fit(X_tr, y_tr)
print("average error:", round(mean_absolute_error(y_te, model.predict(X_te)), 2), "quintals per acre")
for r, f in [(500, 50), (850, 80), (1150, 80)]:
    print(f"rain {r} mm, fertiliser {f} kg -> {model.predict([[r, f]])[0]:.1f} quintals")

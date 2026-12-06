# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 4, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(7)
n = 400
barish = rng.uniform(400, 1200, n)          # मिमी
khad = rng.uniform(0, 150, n)               # किलो प्रति एकड़
# उदाहरण के लिए बनाया गया नियम: बहुत कम या बहुत अधिक बारिश दोनों नुक़सान करती हैं
paidavar = (14 + 14 * np.exp(-((barish - 850) / 250) ** 2)
            + 0.08 * khad - 0.0004 * khad ** 2 + rng.normal(0, 0.8, n))

X = np.column_stack([barish, khad])
X_tr, X_te, y_tr, y_te = train_test_split(X, paidavar, test_size=0.25, random_state=0)
model = RandomForestRegressor(n_estimators=200, random_state=0).fit(X_tr, y_tr)
print("औसत भूल:", round(mean_absolute_error(y_te, model.predict(X_te)), 2), "क्विण्टल प्रति एकड़")
for b, k in [(500, 50), (850, 80), (1150, 80)]:
    print(f"बारिश {b} मिमी, खाद {k} किलो → {model.predict([[b, k]])[0]:.1f} क्विण्टल")

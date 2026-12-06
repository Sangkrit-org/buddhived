# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 4, 4.4 पेड़, जङ्गल और बूस्टिङ्ग
# https://github.com/Sangkrit-org/buddhived

from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
for naam, m in [("डिसीज़न ट्री", DecisionTreeClassifier(max_depth=4, random_state=0)),
                ("रैण्डम फ़ॉरेस्ट", RandomForestClassifier(n_estimators=200, random_state=0)),
                ("ग्रेडिएण्ट बूस्टिङ्ग", HistGradientBoostingClassifier(random_state=0))]:
    ank = cross_val_score(m, X, y, cv=5, scoring="f1")
    print(f"{naam}: F1 = {ank.mean():.3f} ± {ank.std():.3f}")

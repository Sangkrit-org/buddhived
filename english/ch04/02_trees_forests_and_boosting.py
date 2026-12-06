# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 4, 4.4 Trees, forests and boosting
# https://github.com/Sangkrit-org/buddhived

from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.model_selection import cross_val_score
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
for name, m in [("decision tree", DecisionTreeClassifier(max_depth=4, random_state=0)),
                ("random forest", RandomForestClassifier(n_estimators=200, random_state=0)),
                ("gradient boosting", HistGradientBoostingClassifier(random_state=0))]:
    scores = cross_val_score(m, X, y, cv=5, scoring="f1")
    print(f"{name}: F1 = {scores.mean():.3f} ± {scores.std():.3f}")

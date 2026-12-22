# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 4, 4.5 Overfitting: memorising versus understanding
# https://github.com/Sangkrit-org/buddhived

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_moons(n_samples=3000, noise=0.4, random_state=0)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.9, random_state=2)
for depth in [1, 3, 8, None]:
    m = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_tr, y_tr)
    print(f"depth {depth}: training {m.score(X_tr, y_tr):.3f}, test {m.score(X_te, y_te):.3f}")

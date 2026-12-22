# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 4, 4.5 ओवरफ़िटिङ्ग: रटना बनाम समझना
# https://github.com/Sangkrit-org/buddhived

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_moons(n_samples=3000, noise=0.4, random_state=0)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.9, random_state=2)
for gehrai in [1, 3, 8, None]:
    m = DecisionTreeClassifier(max_depth=gehrai, random_state=0).fit(X_tr, y_tr)
    print(f"गहराई {gehrai}: ट्रेनिङ्ग {m.score(X_tr, y_tr):.3f}, परीक्षा {m.score(X_te, y_te):.3f}")

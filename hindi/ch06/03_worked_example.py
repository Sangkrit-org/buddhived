# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 6, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

import numpy as np

shabd = ["सीता", "ने", "पुस्तक", "पढ़ी"]
rng = np.random.default_rng(3)
d = 4
E = rng.normal(size=(4, d))                       # हर शब्द का embedding
Wq, Wk, Wv = (rng.normal(size=(d, d)) for _ in range(3))
Q, K, V = E @ Wq, E @ Wk, E @ Wv

ank = Q @ K.T / np.sqrt(d)                        # हर शब्द हर शब्द को कितना "देखे"
mukhauta = np.triu(np.ones((4, 4), dtype=bool), k=1)
ank[mukhauta] = -np.inf                           # भविष्य छिपाओ
bhaar = np.exp(ank - ank.max(axis=1, keepdims=True))
bhaar /= bhaar.sum(axis=1, keepdims=True)         # softmax: हर पङ्क्ति का जोड़ 1

np.set_printoptions(precision=2, suppress=True)
print(bhaar)
print("हर पङ्क्ति का जोड़:", bhaar.sum(axis=1))
nikas = bhaar @ V                                 # हर शब्द का नया, सन्दर्भ-युक्त वेक्टर
print(nikas.shape)

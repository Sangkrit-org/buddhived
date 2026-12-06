# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 6, Worked example
# https://github.com/Sangkrit-org/buddhived

import numpy as np

words = ["Sita", "read", "the", "book"]
rng = np.random.default_rng(3)
d = 4
E = rng.normal(size=(4, d))                       # an embedding for each word
Wq, Wk, Wv = (rng.normal(size=(d, d)) for _ in range(3))
Q, K, V = E @ Wq, E @ Wk, E @ Wv

scores = Q @ K.T / np.sqrt(d)                     # how much each word "looks at" each word
mask = np.triu(np.ones((4, 4), dtype=bool), k=1)
scores[mask] = -np.inf                            # hide the future
weights = np.exp(scores - scores.max(axis=1, keepdims=True))
weights /= weights.sum(axis=1, keepdims=True)     # softmax: each row adds up to 1

np.set_printoptions(precision=2, suppress=True)
print(weights)
print("sum of each row:", weights.sum(axis=1))
out = weights @ V                                 # a new, context-aware vector for each word
print(out.shape)

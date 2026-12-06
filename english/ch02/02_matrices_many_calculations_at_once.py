# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 2, 2.2 Matrices: many calculations at once
# https://github.com/Sangkrit-org/buddhived

import numpy as np

# 3 fruits × 3 qualities
fruits = np.array([[0.9, 0.3, 1.0],
                   [0.6, 0.8, 1.0],
                   [0.0, 0.1, 0.0]])
# the "importance" of each quality: sweetness is liked more
weights = np.array([2.0, 0.5, 1.0])
print(fruits @ weights)     # each fruit's score: [2.95 2.6  0.05]
print(fruits.shape)         # (3, 3)

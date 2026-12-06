# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 2, 2.1 Vectors: a list of qualities
# https://github.com/Sangkrit-org/buddhived

import numpy as np

mango = np.array([0.9, 0.3, 1.0])
orange = np.array([0.6, 0.8, 1.0])
chilli = np.array([0.0, 0.1, 0.0])


def similarity(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))


print("mango-orange:", round(similarity(mango, orange), 2))   # 0.91
print("mango-chilli:", round(similarity(mango, chilli), 2))   # 0.22

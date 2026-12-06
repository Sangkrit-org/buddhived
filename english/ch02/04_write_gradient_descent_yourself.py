# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 2, 2.5 Write gradient descent yourself
# https://github.com/Sangkrit-org/buddhived

import numpy as np

size = np.array([5, 8, 10, 12, 15], dtype=float)
price = np.array([26, 41, 50, 61, 76], dtype=float)

w, b, eta = 0.0, 0.0, 0.005
for step in range(5001):
    guess = w * size + b
    error = guess - price
    loss = (error ** 2).mean()                 # mean squared error (MSE)
    dw = 2 * (error * size).mean()             # dL/dw
    db = 2 * error.mean()                      # dL/db
    w -= eta * dw
    b -= eta * db
    if step % 1000 == 0:
        print(f"step {step}: loss={loss:.2f}, w={w:.2f}, b={b:.2f}")

print("estimate for 1100 sq ft:", round(w * 11 + b, 1), "lakh")

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 2, 2.5 ग्रेडिएण्ट डिसेण्ट स्वयं लिखो
# https://github.com/Sangkrit-org/buddhived

import numpy as np

aakaar = np.array([5, 8, 10, 12, 15], dtype=float)
keemat = np.array([26, 41, 50, 61, 76], dtype=float)

w, b, eta = 0.0, 0.0, 0.005
for kadam in range(5001):
    anumaan = w * aakaar + b
    galti = anumaan - keemat
    loss = (galti ** 2).mean()                 # माध्य वर्ग त्रुटि (MSE)
    dw = 2 * (galti * aakaar).mean()           # dL/dw
    db = 2 * galti.mean()                      # dL/db
    w -= eta * dw
    b -= eta * db
    if kadam % 1000 == 0:
        print(f"कदम {kadam}: loss={loss:.2f}, w={w:.2f}, b={b:.2f}")

print("1100 वर्ग फ़ुट का अनुमान:", round(w * 11 + b, 1), "लाख")

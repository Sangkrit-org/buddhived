# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 2, 2.1 वेक्टर: गुणों की सूची
# https://github.com/Sangkrit-org/buddhived

import numpy as np

aam = np.array([0.9, 0.3, 1.0])
santra = np.array([0.6, 0.8, 1.0])
mirch = np.array([0.0, 0.1, 0.0])


def samanta(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))


print("आम-सन्तरा:", round(samanta(aam, santra), 2))   # 0.91
print("आम-मिर्च:", round(samanta(aam, mirch), 2))     # 0.22

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 17, 17.2क RL की नींव: नीति, पुरस्कार और policy gradient
# https://github.com/Sangkrit-org/buddhived

import numpy as np

rng = np.random.default_rng(0)
SAMBHAVNA = np.array([0.2, 0.5, 0.8])      # तीन हाथ; नीति को यह पता नहीं
theta = np.zeros(3)                         # नीति के भार (logits)
seekh_dar = 0.5


def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()


for kadam in range(1001):
    niti = softmax(theta)
    samooh = rng.choice(3, size=8, p=niti)                    # एक समूह में 8 प्रयास
    puraskar = (rng.random(8) < SAMBHAVNA[samooh]).astype(float)
    laabh = puraskar - puraskar.mean()                        # समूह के औसत से तुलना
    for a, l in zip(samooh, laabh):
        grad = -niti.copy()
        grad[a] += 1.0                                        # log π(a) का ढलान
        theta += seekh_dar * l * grad / len(samooh)
    if kadam % 250 == 0:
        print(kadam, np.round(niti, 2))

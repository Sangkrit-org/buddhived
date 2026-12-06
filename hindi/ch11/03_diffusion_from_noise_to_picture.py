# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 11, 11.5 Diffusion: शोर से चित्र तक
# https://github.com/Sangkrit-org/buddhived

import numpy as np

rng = np.random.default_rng(0)
x0 = np.sin(np.linspace(0, 2 * np.pi, 8))          # "असली चित्र": एक छोटी तरङ्ग
beta = np.linspace(1e-4, 0.2, 50)                  # हर कदम का शोर
alpha_bar = np.cumprod(1 - beta)

for t in [0, 10, 25, 49]:
    shor = rng.standard_normal(x0.shape)
    xt = np.sqrt(alpha_bar[t]) * x0 + np.sqrt(1 - alpha_bar[t]) * shor
    mel = np.corrcoef(x0, xt)[0, 1]
    print(f"कदम {t:2d}: मूल से मेल {mel:+.2f}")

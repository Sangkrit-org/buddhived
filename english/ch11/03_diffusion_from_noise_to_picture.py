# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 11, 11.5 Diffusion: from noise to picture
# https://github.com/Sangkrit-org/buddhived

import numpy as np

rng = np.random.default_rng(0)
x0 = np.sin(np.linspace(0, 2 * np.pi, 8))          # the "real picture": a small wave
beta = np.linspace(1e-4, 0.2, 50)                  # the noise at each step
alpha_bar = np.cumprod(1 - beta)

for t in [0, 10, 25, 49]:
    noise = rng.standard_normal(x0.shape)
    xt = np.sqrt(alpha_bar[t]) * x0 + np.sqrt(1 - alpha_bar[t]) * noise
    match = np.corrcoef(x0, xt)[0, 1]
    print(f"step {t:2d}: match with the original {match:+.2f}")

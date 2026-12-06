# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 2, 2.3 Probability and statistics
# https://github.com/Sangkrit-org/buddhived

import numpy as np

rng = np.random.default_rng(0)
die = rng.integers(1, 7, size=10_000)
print("share of sixes:", (die == 6).mean())      # about 0.167

# Bayes: 20% of messages are spam; "prize" appears in 60% of spam and 5% of normal messages
p_spam, p_prize_spam, p_prize_normal = 0.20, 0.60, 0.05
p_prize = p_prize_spam * p_spam + p_prize_normal * (1 - p_spam)
print("chance of spam if 'prize' appears:", round(p_prize_spam * p_spam / p_prize, 2))   # 0.75

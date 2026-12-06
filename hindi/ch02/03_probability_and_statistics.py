# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 2, 2.3 प्रायिकता और साङ्ख्यिकी
# https://github.com/Sangkrit-org/buddhived

import numpy as np

rng = np.random.default_rng(0)
paasa = rng.integers(1, 7, size=10_000)
print("6 आने का अनुपात:", (paasa == 6).mean())      # लगभग 0.167

# बेज़: 20% सन्देश स्पैम हैं; स्पैम में 60% में "इनाम" होता है, सामान्य में 5% में
p_spam, p_inam_spam, p_inam_saamaanya = 0.20, 0.60, 0.05
p_inam = p_inam_spam * p_spam + p_inam_saamaanya * (1 - p_spam)
print("'इनाम' हो तो स्पैम की सम्भावना:", round(p_inam_spam * p_spam / p_inam, 2))   # 0.75

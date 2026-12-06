# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 2, 2.2 मैट्रिक्स: एक साथ बहुत-सी गणना
# https://github.com/Sangkrit-org/buddhived

import numpy as np

# 3 फल × 3 गुण
phal = np.array([[0.9, 0.3, 1.0],
                 [0.6, 0.8, 1.0],
                 [0.0, 0.1, 0.0]])
# हर गुण का "महत्त्व": मीठापन ज़्यादा पसन्द है
bhar = np.array([2.0, 0.5, 1.0])
print(phal @ bhar)        # हर फल का अङ्क: [2.95 2.6  0.05]
print(phal.shape)         # (3, 3)

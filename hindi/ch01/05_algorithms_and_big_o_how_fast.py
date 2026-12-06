# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 1, 1.11 एल्गोरिद्म और Big-O: कितना तेज़?
# https://github.com/Sangkrit-org/buddhived

import bisect
import time

sankhya = list(range(0, 2_000_000, 2))       # 10 लाख सम सङ्ख्याएँ, क्रम में
khoj = 1_999_998

t = time.perf_counter()
mila = khoj in sankhya                        # O(n): एक-एक करके
t1 = time.perf_counter() - t

t = time.perf_counter()
i = bisect.bisect_left(sankhya, khoj)         # O(log n): आधा-आधा करके
mila2 = i < len(sankhya) and sankhya[i] == khoj
t2 = time.perf_counter() - t

print(f"रेखीय: {t1 * 1000:.2f} ms, द्विभाजन: {t2 * 1000:.4f} ms")

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 4, 4.6 क्लस्टरिङ्ग
# https://github.com/Sangkrit-org/buddhived

import numpy as np
from sklearn.cluster import KMeans

# ग्राहक: [महीने की ख़रीद (हज़ार रुपये), महीने में आने की बार]
grahak = np.array([[2, 3], [2.5, 4], [3, 3], [15, 12], [14, 10], [16, 11], [7, 25], [8, 22]])
km = KMeans(n_clusters=3, n_init=10, random_state=0).fit(grahak)
print(km.labels_)
print(np.round(km.cluster_centers_, 1))

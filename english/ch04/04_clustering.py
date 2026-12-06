# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 4, 4.6 Clustering
# https://github.com/Sangkrit-org/buddhived

import numpy as np
from sklearn.cluster import KMeans

# customers: [monthly purchases (thousand rupees), visits per month]
customers = np.array([[2, 3], [2.5, 4], [3, 3], [15, 12], [14, 10], [16, 11], [7, 25], [8, 22]])
km = KMeans(n_clusters=3, n_init=10, random_state=0).fit(customers)
print(km.labels_)
print(np.round(km.cluster_centers_, 1))

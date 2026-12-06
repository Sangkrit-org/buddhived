# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 17, 17.2a The foundation of RL: policy, reward and policy gradient
# https://github.com/Sangkrit-org/buddhived

import numpy as np

rng = np.random.default_rng(0)
PROB = np.array([0.2, 0.5, 0.8])           # three arms; the policy does not know this
theta = np.zeros(3)                         # the policy's weights (logits)
lr = 0.5


def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()


for step in range(1001):
    policy = softmax(theta)
    group = rng.choice(3, size=8, p=policy)                    # 8 tries in one group
    reward = (rng.random(8) < PROB[group]).astype(float)
    advantage = reward - reward.mean()                         # compare with the group's average
    for a, adv in zip(group, advantage):
        grad = -policy.copy()
        grad[a] += 1.0                                         # the slope of log π(a)
        theta += lr * adv * grad / len(group)
    if step % 250 == 0:
        print(step, np.round(policy, 2))

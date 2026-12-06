# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 6, 6.8 New architectures: Mixture-of-Experts and state-space models
# https://github.com/Sangkrit-org/buddhived

import torch
import torch.nn as nn
import torch.nn.functional as F


class MoE(nn.Module):
    """A small Mixture-of-Experts: choose k experts for each token."""

    def __init__(self, d=64, n_experts=8, k=2):
        super().__init__()
        self.k = k
        self.router = nn.Linear(d, n_experts)
        self.experts = nn.ModuleList(
            nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))
            for _ in range(n_experts))

    def forward(self, x):                          # x: (tokens, d)
        scores = self.router(x)                    # (tokens, experts)
        weight, chosen = scores.topk(self.k, dim=-1)   # the k best for each token
        weight = F.softmax(weight, dim=-1)
        out = torch.zeros_like(x)
        for j in range(self.k):
            for e in chosen[:, j].unique().tolist():
                m = chosen[:, j] == e              # this expert's tokens
                out[m] += weight[m, j, None] * self.experts[e](x[m])
        return out, chosen


torch.manual_seed(0)
moe = MoE()
y, chosen = moe(torch.randn(10, 64))
print(y.shape)                                     # torch.Size([10, 64])
print(torch.bincount(chosen.flatten(), minlength=8))   # how many tokens each expert got

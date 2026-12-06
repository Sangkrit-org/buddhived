# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 6, 6.8 नये वास्तु: Mixture-of-Experts और state-space मॉडल
# https://github.com/Sangkrit-org/buddhived

import torch
import torch.nn as nn
import torch.nn.functional as F


class MoE(nn.Module):
    """छोटा Mixture-of-Experts: हर टोकन के लिए k विशेषज्ञ चुनो।"""

    def __init__(self, d=64, visheshagya=8, k=2):
        super().__init__()
        self.k = k
        self.router = nn.Linear(d, visheshagya)
        self.experts = nn.ModuleList(
            nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))
            for _ in range(visheshagya))

    def forward(self, x):                        # x: (टोकन, d)
        ank = self.router(x)                     # (टोकन, विशेषज्ञ)
        bhar, chune = ank.topk(self.k, dim=-1)   # हर टोकन के k सर्वोत्तम
        bhar = F.softmax(bhar, dim=-1)
        out = torch.zeros_like(x)
        for j in range(self.k):
            for e in chune[:, j].unique().tolist():
                m = chune[:, j] == e             # इस विशेषज्ञ के टोकन
                out[m] += bhar[m, j, None] * self.experts[e](x[m])
        return out, chune


torch.manual_seed(0)
moe = MoE()
y, chune = moe(torch.randn(10, 64))
print(y.shape)                                   # torch.Size([10, 64])
print(torch.bincount(chune.flatten(), minlength=8))   # किस विशेषज्ञ को कितने टोकन

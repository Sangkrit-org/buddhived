# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 10, 10.3 LoRA: not the whole model, a small addition
# https://github.com/Sangkrit-org/buddhived

import torch
from torch import nn

torch.manual_seed(0)


class LoRALinear(nn.Module):
    """A frozen Linear layer + a small trainable B·A addition."""

    def __init__(self, base: nn.Linear, r: int = 4, alpha: int = 8):
        super().__init__()
        self.base = base
        for p in self.base.parameters():
            p.requires_grad = False                      # freeze the original knowledge
        self.A = nn.Parameter(torch.randn(r, base.in_features) * 0.01)
        self.B = nn.Parameter(torch.zeros(base.out_features, r))   # zero change at the start
        self.scale = alpha / r

    def forward(self, x):
        return self.base(x) + self.scale * (x @ self.A.T @ self.B.T)


base = nn.Linear(64, 64)
lora = LoRALinear(base, r=4)
trainable = sum(p.numel() for p in lora.parameters() if p.requires_grad)
total = sum(p.numel() for p in lora.parameters())
print(f"trainable weights: {trainable} / {total}")

# a new task: learn to shift the output by a fixed low-rank change
target = nn.Linear(64, 64)
with torch.no_grad():
    target.weight.copy_(base.weight + 0.5 * torch.randn(64, 2) @ torch.randn(2, 64) / 8)
    target.bias.copy_(base.bias)
opt = torch.optim.Adam([lora.A, lora.B], lr=1e-2)
for step in range(800):
    x = torch.randn(128, 64)
    loss = ((lora(x) - target(x)) ** 2).mean()
    opt.zero_grad()
    loss.backward()
    opt.step()
print(f"final loss: {loss.item():.5f}")

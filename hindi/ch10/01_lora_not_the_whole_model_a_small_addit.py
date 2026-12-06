# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 10, 10.3 LoRA: पूरा मॉडल नहीं, एक छोटा जोड़
# https://github.com/Sangkrit-org/buddhived

import torch
from torch import nn

torch.manual_seed(0)


class LoRALinear(nn.Module):
    """जमी हुई Linear परत + सीखने योग्य छोटा B·A जोड़।"""

    def __init__(self, mool: nn.Linear, r: int = 4, alpha: int = 8):
        super().__init__()
        self.mool = mool
        for p in self.mool.parameters():
            p.requires_grad = False                      # मूल ज्ञान जमा दो
        self.A = nn.Parameter(torch.randn(r, mool.in_features) * 0.01)
        self.B = nn.Parameter(torch.zeros(mool.out_features, r))   # शुरू में बदलाव शून्य
        self.scale = alpha / r

    def forward(self, x):
        return self.mool(x) + self.scale * (x @ self.A.T @ self.B.T)


mool = nn.Linear(64, 64)
lora = LoRALinear(mool, r=4)
seekhne_yogya = sum(p.numel() for p in lora.parameters() if p.requires_grad)
kul = sum(p.numel() for p in lora.parameters())
print(f"सीखने योग्य भार: {seekhne_yogya} / {kul}")

# नया काम: आउटपुट को एक निश्चित छोटे-rank बदलाव से खिसकाना सीखो
lakshya = nn.Linear(64, 64)
with torch.no_grad():
    lakshya.weight.copy_(mool.weight + 0.5 * torch.randn(64, 2) @ torch.randn(2, 64) / 8)
    lakshya.bias.copy_(mool.bias)
opt = torch.optim.Adam([lora.A, lora.B], lr=1e-2)
for kadam in range(800):
    x = torch.randn(128, 64)
    loss = ((lora(x) - lakshya(x)) ** 2).mean()
    opt.zero_grad()
    loss.backward()
    opt.step()
print(f"अन्तिम loss: {loss.item():.5f}")

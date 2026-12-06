# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 6, 6.6 छोटा GPT शून्य से
# https://github.com/Sangkrit-org/buddhived

import torch
from torch import nn
from torch.nn import functional as F

torch.manual_seed(0)
paath = ("सत्यमेव जयते। जो काम तुम रोज़ दोहराते हो, उसे एक बार सिखा दो, फिर सौंप दो। "
         "घर पर शिक्षा, घर से काम। परिवार ही उपक्रम है। विद्या ददाति विनयम्। ") * 40
akshar = sorted(set(paath))
stoi = {a: i for i, a in enumerate(akshar)}
itos = {i: a for a, i in stoi.items()}
data = torch.tensor([stoi[a] for a in paath])

V, T, C, H, L = len(akshar), 32, 64, 4, 2      # शब्दकोश, सन्दर्भ, चौड़ाई, सिर, ब्लॉक


class Block(nn.Module):
    def __init__(self):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(C), nn.LayerNorm(C)
        self.attn = nn.MultiheadAttention(C, H, batch_first=True)
        self.ff = nn.Sequential(nn.Linear(C, 4 * C), nn.GELU(), nn.Linear(4 * C, C))

    def forward(self, x):
        t = x.size(1)
        mask = torch.triu(torch.ones(t, t, dtype=torch.bool), diagonal=1)   # भविष्य छिपाओ
        h = self.ln1(x)
        x = x + self.attn(h, h, h, attn_mask=mask, need_weights=False)[0]   # residual
        return x + self.ff(self.ln2(x))


class ChhotaGPT(nn.Module):
    def __init__(self):
        super().__init__()
        self.tok = nn.Embedding(V, C)
        self.pos = nn.Embedding(T, C)
        self.blocks = nn.Sequential(*[Block() for _ in range(L)])
        self.ln = nn.LayerNorm(C)
        self.head = nn.Linear(C, V)

    def forward(self, idx):
        x = self.tok(idx) + self.pos(torch.arange(idx.size(1)))
        return self.head(self.ln(self.blocks(x)))

    @torch.no_grad()
    def likho(self, idx, n, taapmaan=0.8):
        for _ in range(n):
            logits = self(idx[:, -T:])[:, -1, :] / taapmaan
            agla = torch.multinomial(F.softmax(logits, dim=-1), 1)
            idx = torch.cat([idx, agla], dim=1)
        return idx


model = ChhotaGPT()
opt = torch.optim.AdamW(model.parameters(), lr=3e-3)
for kadam in range(600):
    i = torch.randint(0, len(data) - T - 1, (32,))
    x = torch.stack([data[j:j + T] for j in i])
    y = torch.stack([data[j + 1:j + T + 1] for j in i])      # हर स्थान का "अगला अक्षर"
    loss = F.cross_entropy(model(x).reshape(-1, V), y.reshape(-1))
    opt.zero_grad()
    loss.backward()
    opt.step()
    if kadam % 200 == 0:
        print(f"कदम {kadam}: loss {loss.item():.3f}")

shuru = torch.tensor([[stoi["घ"]]])
print("".join(itos[int(i)] for i in model.likho(shuru, 60)[0]))

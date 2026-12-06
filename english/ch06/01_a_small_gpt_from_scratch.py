# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 6, 6.6 A small GPT from scratch
# https://github.com/Sangkrit-org/buddhived

import torch
from torch import nn
from torch.nn import functional as F

torch.manual_seed(0)
text = ("Satyameva jayate. Whatever you do every day, teach it once, then hand it over. "
        "Education at home, work from home. The family is the enterprise. ") * 40
chars = sorted(set(text))
stoi = {a: i for i, a in enumerate(chars)}
itos = {i: a for a, i in stoi.items()}
data = torch.tensor([stoi[a] for a in text])

V, T, C, H, L = len(chars), 32, 64, 4, 2      # vocabulary, context, width, heads, blocks


class Block(nn.Module):
    def __init__(self):
        super().__init__()
        self.ln1, self.ln2 = nn.LayerNorm(C), nn.LayerNorm(C)
        self.attn = nn.MultiheadAttention(C, H, batch_first=True)
        self.ff = nn.Sequential(nn.Linear(C, 4 * C), nn.GELU(), nn.Linear(4 * C, C))

    def forward(self, x):
        t = x.size(1)
        mask = torch.triu(torch.ones(t, t, dtype=torch.bool), diagonal=1)   # hide the future
        h = self.ln1(x)
        x = x + self.attn(h, h, h, attn_mask=mask, need_weights=False)[0]   # residual
        return x + self.ff(self.ln2(x))


class TinyGPT(nn.Module):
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
    def write(self, idx, n, temperature=0.8):
        for _ in range(n):
            logits = self(idx[:, -T:])[:, -1, :] / temperature
            nxt = torch.multinomial(F.softmax(logits, dim=-1), 1)
            idx = torch.cat([idx, nxt], dim=1)
        return idx


model = TinyGPT()
opt = torch.optim.AdamW(model.parameters(), lr=3e-3)
for step in range(600):
    i = torch.randint(0, len(data) - T - 1, (32,))
    x = torch.stack([data[j:j + T] for j in i])
    y = torch.stack([data[j + 1:j + T + 1] for j in i])      # the "next character" at every position
    loss = F.cross_entropy(model(x).reshape(-1, V), y.reshape(-1))
    opt.zero_grad()
    loss.backward()
    opt.step()
    if step % 200 == 0:
        print(f"step {step}: loss {loss.item():.3f}")

start = torch.tensor([[stoi["E"]]])
print("".join(itos[int(i)] for i in model.write(start, 60)[0]))

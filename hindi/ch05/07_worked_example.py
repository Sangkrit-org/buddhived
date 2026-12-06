# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 5, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

import torch
from sklearn.datasets import load_digits
from sklearn.metrics import confusion_matrix
from torch import nn

torch.manual_seed(1)
d = load_digits()
X = torch.tensor(d.data / 16.0, dtype=torch.float32)
y = torch.tensor(d.target)
X_tr, y_tr, X_te, y_te = X[:1400], y[:1400], X[1400:], y[1400:]

model = nn.Sequential(nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 10))
opt = torch.optim.Adam(model.parameters(), lr=0.01)
for yug in range(60):
    loss = nn.functional.cross_entropy(model(X_tr), y_tr)
    opt.zero_grad(); loss.backward(); opt.step()

with torch.no_grad():
    anuman = model(X_te).argmax(1)
print("सटीकता:", round((anuman == y_te).float().mean().item(), 3))
cm = confusion_matrix(y_te, anuman)
galtiyan = [(cm[i, j], i, j) for i in range(10) for j in range(10) if i != j and cm[i, j] > 0]
for ginti, sach, socha in sorted(galtiyan, reverse=True)[:3]:
    print(f"{sach} को {ginti} बार {socha} समझा")

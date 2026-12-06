# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 5, 5.5 चित्रों के लिए CNN
# https://github.com/Sangkrit-org/buddhived

import torch
from sklearn.datasets import load_digits
from torch import nn

torch.manual_seed(0)
d = load_digits()
X = torch.tensor(d.images / 16.0, dtype=torch.float32).unsqueeze(1)   # (N, 1, 8, 8)
y = torch.tensor(d.target)
X_tr, y_tr, X_te, y_te = X[:1500], y[:1500], X[1500:], y[1500:]

cnn = nn.Sequential(
    nn.Conv2d(1, 16, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),   # 8x8 -> 4x4
    nn.Conv2d(16, 32, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),  # 4x4 -> 2x2
    nn.Flatten(), nn.Linear(32 * 2 * 2, 10),
)
opt = torch.optim.Adam(cnn.parameters(), lr=0.01)
loss_fn = nn.CrossEntropyLoss()

for yug in range(15):
    for i in range(0, len(X_tr), 64):               # 64 चित्रों के बैच
        xb, yb = X_tr[i:i + 64], y_tr[i:i + 64]
        loss = loss_fn(cnn(xb), yb)
        opt.zero_grad()
        loss.backward()
        opt.step()

with torch.no_grad():
    sahi = (cnn(X_te).argmax(1) == y_te).float().mean()
print(f"परीक्षा सटीकता: {sahi:.3f}")

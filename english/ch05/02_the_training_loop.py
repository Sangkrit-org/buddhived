# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 5, 5.4 The training loop
# https://github.com/Sangkrit-org/buddhived

import torch
from sklearn.datasets import make_moons
from torch import nn

torch.manual_seed(0)
X, y = make_moons(n_samples=1000, noise=0.2, random_state=0)
X, y = torch.tensor(X, dtype=torch.float32), torch.tensor(y)
X_tr, y_tr, X_te, y_te = X[:800], y[:800], X[800:], y[800:]

model = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 32), nn.ReLU(), nn.Linear(32, 2))
loss_fn = nn.CrossEntropyLoss()
opt = torch.optim.Adam(model.parameters(), lr=0.01)

for epoch in range(300):
    pred = model(X_tr)
    loss = loss_fn(pred, y_tr)
    opt.zero_grad()
    loss.backward()
    opt.step()

with torch.no_grad():
    correct = (model(X_te).argmax(1) == y_te).float().mean()
print(f"final loss {loss.item():.3f}, test accuracy {correct:.3f}")

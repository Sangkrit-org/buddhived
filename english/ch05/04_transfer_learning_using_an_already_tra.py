# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 5, 5.7 Transfer learning: using an already-trained model
# https://github.com/Sangkrit-org/buddhived

import torch
from torch import nn
from torchvision import models

model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)
for p in model.parameters():
    p.requires_grad = False                         # freeze the old knowledge
model.fc = nn.Linear(model.fc.in_features, 3)       # new layer: 3 classes
opt = torch.optim.Adam(model.fc.parameters(), lr=1e-3)
# now run the training loop of 5.4 on your own images (224x224)

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 5, 5.9 Vision Transformer: images are tokens too
# https://github.com/Sangkrit-org/buddhived

from torch import nn
from torchvision import models

model = models.vit_b_16(weights=models.ViT_B_16_Weights.DEFAULT)
for p in model.parameters():
    p.requires_grad = False                                       # freeze the old knowledge
model.heads.head = nn.Linear(model.heads.head.in_features, 3)     # new layer: 3 classes
# as in 5.7, train only the new layer; images 224x224, and the GPU of 5.6

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 5, 5.7 Transfer learning: पहले से सीखे मॉडल का प्रयोग
# https://github.com/Sangkrit-org/buddhived

import torch
from torch import nn
from torchvision import models

model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)
for p in model.parameters():
    p.requires_grad = False                         # पुराना ज्ञान जमा दो
model.fc = nn.Linear(model.fc.in_features, 3)       # नई परत: 3 श्रेणियाँ
opt = torch.optim.Adam(model.fc.parameters(), lr=1e-3)
# अब अपने चित्रों (224x224) पर 5.4 वाला ट्रेनिङ्ग-चक्र चलाओ

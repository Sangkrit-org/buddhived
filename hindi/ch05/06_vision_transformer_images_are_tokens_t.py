# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 5, 5.9 Vision Transformer: चित्र भी टोकन हैं
# https://github.com/Sangkrit-org/buddhived

from torch import nn
from torchvision import models

model = models.vit_b_16(weights=models.ViT_B_16_Weights.DEFAULT)
for p in model.parameters():
    p.requires_grad = False                                       # पुराना ज्ञान जमा दो
model.heads.head = nn.Linear(model.heads.head.in_features, 3)     # नई परत: 3 श्रेणियाँ
# 5.7 की तरह केवल नई परत सिखाओ; चित्र 224x224, और 5.6 वाला GPU

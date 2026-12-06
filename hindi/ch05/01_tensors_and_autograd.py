# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 5, 5.2 Tensor और autograd
# https://github.com/Sangkrit-org/buddhived

import torch

w = torch.tensor(2.0, requires_grad=True)
x = torch.tensor(3.0)
loss = (w * x - 12) ** 2        # चाहते हैं w*x = 12, यानी w = 4
loss.backward()                 # autograd: dL/dw स्वयं निकलता है
print(w.grad)                   # 2*(w*x-12)*x = 2*(6-12)*3 = -36

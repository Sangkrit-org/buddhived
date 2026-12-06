# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 5, 5.2 Tensors and autograd
# https://github.com/Sangkrit-org/buddhived

import torch

w = torch.tensor(2.0, requires_grad=True)
x = torch.tensor(3.0)
loss = (w * x - 12) ** 2        # we want w*x = 12, that is, w = 4
loss.backward()                 # autograd: dL/dw is worked out automatically
print(w.grad)                   # 2*(w*x-12)*x = 2*(6-12)*3 = -36

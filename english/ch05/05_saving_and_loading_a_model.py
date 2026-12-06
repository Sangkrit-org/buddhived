# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 5, 5.8 Saving and loading a model
# https://github.com/Sangkrit-org/buddhived

# Continues 03_cnns_for_images.py: run it in the same session as 03_cnns_for_images.py (the notebook does this).

torch.save(cnn.state_dict(), "digit_cnn.pt")
cnn.load_state_dict(torch.load("digit_cnn.pt"))
cnn.eval()

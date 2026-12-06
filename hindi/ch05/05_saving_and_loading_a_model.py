# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 5, 5.8 मॉडल सहेजना और लौटाना
# https://github.com/Sangkrit-org/buddhived

# यह 03_cnns_for_images.py के आगे का कोड है: इसे 03_cnns_for_images.py के साथ एक ही सत्र में चलाएँ (नोटबुक में यही होता है)।

torch.save(cnn.state_dict(), "ank_cnn.pt")
cnn.load_state_dict(torch.load("ank_cnn.pt"))
cnn.eval()

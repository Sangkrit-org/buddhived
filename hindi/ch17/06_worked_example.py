# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 17, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

# यह 03_designing_rewards_and_their_dangers.py के आगे का कोड है: इसे 03_designing_rewards_and_their_dangers.py के साथ एक ही सत्र में चलाएँ (नोटबुक में यही होता है)।

namoone = [
    "<soch>156 + 220 = 376, 500 − 376 = 124</soch><uttar>124</uttar>",   # सही, ढाँचे में
    "<uttar>124</uttar>",                                              # सही, बिना सोच
    "<soch>शायद 124 या 126</soch><uttar>124</uttar><uttar>126</uttar>",  # चालाकी: दो उत्तर
    "<soch>500 − 356</soch><uttar>144</uttar>",                        # ग़लत, पर ढाँचा ठीक
]
c = [[{"content": n}] for n in namoone]
sahi = [124] * len(namoone)
kul = [a + b for a, b in zip(sahi_uttar_puraskar(c, sahi), dhaancha_puraskar(c))]
print(kul)        # [1.2, 1.0, 0.0, 0.2]

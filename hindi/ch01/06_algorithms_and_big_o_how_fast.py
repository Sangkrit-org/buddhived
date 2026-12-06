# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 1, 1.11 एल्गोरिद्म और Big-O: कितना तेज़?
# https://github.com/Sangkrit-org/buddhived

def dohraav_dheema(suchi):          # O(n²): हर जोड़ी की तुलना
    for i in range(len(suchi)):
        for j in range(i + 1, len(suchi)):
            if suchi[i] == suchi[j]:
                return True
    return False


def dohraav_tez(suchi):             # O(n): set एक बार में
    return len(set(suchi)) != len(suchi)

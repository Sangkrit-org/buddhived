# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 1, 1.6 क्लास: डेटा और काम एक साथ
# https://github.com/Sangkrit-org/buddhived

class Khata:
    """एक व्यक्ति का लेन-देन खाता।"""

    def __init__(self, naam: str):
        self.naam = naam
        self.shesh = 0.0

    def jama(self, rakam: float) -> None:
        if rakam <= 0:
            raise ValueError("रकम शून्य से अधिक हो")
        self.shesh += rakam

    def nikaalo(self, rakam: float) -> None:
        if rakam > self.shesh:
            raise ValueError("शेष राशि कम है")
        self.shesh -= rakam


k = Khata("सीता")
k.jama(500)
k.nikaalo(120)
print(k.naam, k.shesh)        # सीता 380.0

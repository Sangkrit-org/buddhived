# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 1, 1.5 फ़ङ्क्शन, लिस्ट और डिक्शनरी
# https://github.com/Sangkrit-org/buddhived

def kul_kharch(kharche: dict) -> float:
    """डिक्शनरी के सारे खर्च जोड़कर लौटाता है।"""
    return sum(kharche.values())


kharche = {"राशन": 4200, "बिजली": 1350, "दूध": 1800, "किताबें": 650}
print("कुल खर्च:", kul_kharch(kharche))                  # 8000
print("सबसे बड़ा खर्च:", max(kharche, key=kharche.get))   # राशन

# लिस्ट-कॉम्प्रिहेंशन: एक पङ्क्ति में नई लिस्ट
bade = [mad for mad, r in kharche.items() if r > 1000]
print(bade)                                               # ['राशन', 'बिजली', 'दूध']

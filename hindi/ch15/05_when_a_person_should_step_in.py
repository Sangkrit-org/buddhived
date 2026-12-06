# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 15, 15.7 मनुष्य कब बीच में आए
# https://github.com/Sangkrit-org/buddhived

def manushya_ko_saunpo(kaam: str, karan: str, ab_tak: str) -> str:
    """एजेण्ट स्वयं तय न कर सके तो मनुष्य को पूरा सन्दर्भ देकर सौंपो।"""
    sandesh = f"मनुष्य की आवश्यकता\nकाम: {kaam}\nकारण: {karan}\nअब तक: {ab_tak}"
    with open("saunpe_gaye.txt", "a", encoding="utf-8") as f:
        f.write(sandesh + "\n\n")
    return "काम मनुष्य को सौंप दिया गया। उत्तर आने तक आगे मत बढ़ो।"

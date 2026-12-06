# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 14, 14.7 अपना नया सहायक गढ़ो
# https://github.com/Sangkrit-org/buddhived

# ये पङ्क्तियाँ sahayak.py में जोड़ें।

ANK_FILE = GHAR / "ank.csv"

def ank_jodo(naam: str, vishay: str, ank: float) -> str:
    """किसी बच्चे के किसी विषय की परीक्षा के अङ्क दर्ज करता है।

    Args:
      naam: बच्चे का नाम
      vishay: विषय, जैसे गणित
      ank: प्राप्त अङ्क (100 में से)
    """
    _jodo(ANK_FILE, ["तिथि", "नाम", "विषय", "अङ्क"], [date.today().isoformat(), naam, vishay, float(ank)])
    return f"दर्ज किया: {naam}, {vishay}, {ank}"

UPKARAN["ank_jodo"] = ank_jodo

SWAROOP["shikshak"] = {
    "naam": "शिक्षक",
    "kaam": "तुम घर के शिक्षक हो। बच्चों के अङ्क दर्ज करो, और कमज़ोर विषयों के लिए अभ्यास-प्रश्न बनाकर फ़ाइल में रखो।",
    "upkaran": ["aaj_ki_tithi", "ank_jodo", "file_likho", "yaad_rakho"],
}

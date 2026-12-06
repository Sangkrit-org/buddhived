# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 15, 15.6 Orchestration: कई एजेण्ट, एक काम
# https://github.com/Sangkrit-org/buddhived

import json
import ollama

MODEL = "qwen3:8b"


def karyakarta(kaam: str, bhoomika: str) -> str:
    """अलग सन्दर्भ वाला कार्यकर्ता: केवल अपना काम देखता है, केवल परिणाम लौटाता है।"""
    r = ollama.chat(model=MODEL, think=False, messages=[
        {"role": "system", "content": bhoomika},
        {"role": "user", "content": kaam}])
    return r.message.content


def prabandhak(lakshya: str) -> str:
    r = ollama.chat(model=MODEL, think=False, format="json", messages=[{"role": "user", "content":
        f"लक्ष्य: {lakshya}\nइसे अधिकतम 3 स्वतन्त्र उप-कामों में बाँटो। केवल JSON लौटाओ: "
        '{"kaam": ["...", "..."]}'}])
    up_kaam = json.loads(r.message.content)["kaam"][:3]
    parinaam = [karyakarta(k, "तुम एक सावधान सहायक हो। छोटा, तथ्यपूर्ण उत्तर दो।")
                for k in up_kaam]
    joda = "\n\n".join(f"उप-काम: {k}\nपरिणाम: {p}" for k, p in zip(up_kaam, parinaam))
    return karyakarta(f"लक्ष्य: {lakshya}\n\n{joda}\n\nइन्हें जोड़कर एक पूरा उत्तर लिखो।",
                      "तुम सम्पादक हो।")


print(prabandhak("दीपावली पर किराना दुकान के लिए एक सप्ताह की तैयारी-योजना"))

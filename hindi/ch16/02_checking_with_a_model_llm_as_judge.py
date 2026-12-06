# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 16, 16.4 मॉडल से जाँच (LLM-as-judge)
# https://github.com/Sangkrit-org/buddhived

NIRNAYAK = "qwen3:14b"       # परीक्षक मॉडल; उत्तर देने वाले से बड़ा हो तो अच्छा

KASAUTI = """तुम एक सख़्त परीक्षक हो। उत्तर को इन तीन कसौटियों पर जाँचो:
1. सत्यता: हर तथ्य दिए गए सन्दर्भ से समर्थित है।
2. पूर्णता: प्रश्न के हर भाग का उत्तर है।
3. भाषा: सरल, शुद्ध हिन्दी।
पहले हर कसौटी पर एक पङ्क्ति का कारण लिखो, फिर अन्त में केवल यह JSON:
{"satyata": 0 या 1, "poornata": 0 या 1, "bhasha": 0 या 1}"""


def jaj(prashn: str, sandarbh: str, uttar: str) -> dict:
    r = ollama.chat(model=NIRNAYAK, think=False, messages=[
        {"role": "system", "content": KASAUTI},
        {"role": "user", "content": f"सन्दर्भ:\n{sandarbh}\n\nप्रश्न: {prashn}\n\nउत्तर:\n{uttar}"}])
    paath = r.message.content
    return json.loads(paath[paath.rfind("{"):])


def sahmati(mere: list[int], jaj_ke: list[int]) -> float:
    """मेरे और परीक्षक के निर्णय कितने मेल खाते हैं।"""
    return sum(a == b for a, b in zip(mere, jaj_ke)) / len(mere)

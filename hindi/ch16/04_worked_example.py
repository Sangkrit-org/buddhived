# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 16, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

# यह 01_checking_with_code.py के आगे का कोड है: इसे 01_checking_with_code.py के साथ एक ही सत्र में चलाएँ (नोटबुक में यही होता है)।

SANDESH_K = "तुम किराना दुकान के सहायक हो। भाव-सूची से उत्तर दो।"
SANDESH_KH = SANDESH_K + (" भाव-सूची में जानकारी न हो तो साफ़ लिखो: 'यह जानकारी नहीं है।' "
                          "उदाहरण: 'दाल?' → 'दाल 110 रुपये किलो।' 'केसर?' → 'यह जानकारी नहीं है।'")


def tantra_bana(system_sandesh):
    def tantra(prashn):
        r = ollama.chat(model="qwen3:8b", think=False, messages=[
            {"role": "system", "content": system_sandesh},
            {"role": "user", "content": prashn}])
        return r.message.content
    return tantra


for naam, s in [("क", SANDESH_K), ("ख", SANDESH_KH)]:
    p = pariksha_chalao(tantra_bana(s))
    print(naam, round(p["ausat"], 2), round(p["sada_sahi"], 2))

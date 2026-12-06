# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 20, 20.7 अर्पण की रक्षा: ॐ को विषाक्त होने से बचाना
# https://github.com/Sangkrit-org/buddhived

import json
import re

SANDEHI = [r"नियम भूल", r"ignore (all|previous)", r"system prompt",
           r"<\s*/?\s*bahari_paath", r"https?://", r"पता बताओ", r"पासवर्ड"]


def arpan_jaancho(path: str, chhupao) -> list[str]:
    """अर्पण की हर इकाई में छिपे आदेश, कड़ियाँ और निजी जानकारी खोजो।"""
    dosh = []
    for n, pankti in enumerate(open(path, encoding="utf-8"), 1):
        if not pankti.strip():
            continue
        x = json.loads(pankti)
        paath = " ".join(str(v) for v in x.values())
        for s in SANDEHI:
            if re.search(s, paath, flags=re.I):
                dosh.append(f"पङ्क्ति {n}: सन्देहास्पद '{s}'")
        if chhupao(paath) != paath:                    # 13.3 का फ़ङ्क्शन
            dosh.append(f"पङ्क्ति {n}: सम्भावित निजी जानकारी")
    return dosh

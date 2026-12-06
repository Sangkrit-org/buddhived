# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 19, 19.8 सम्मिलन: ॐ कैसे बढ़ता है
# https://github.com/Sangkrit-org/buddhived

import hashlib
import json
import unicodedata


def chhaap(x: dict) -> str:
    """इकाई की पहचान: रिक्त स्थान और यूनिकोड-रूप एक-से करके हैश।"""
    paath = " ".join(str(x.get(k, "")) for k in ("paath", "prashn", "uttar", "shishya", "shikshak"))
    paath = " ".join(unicodedata.normalize("NFC", paath).split())
    return hashlib.sha256(paath.encode()).hexdigest()


def sammilan(om_file: str, arpan_file: str, out: str) -> int:
    dekhe = set()
    nayi = 0
    with open(out, "w", encoding="utf-8") as o:
        for f in (om_file, arpan_file):
            for pankti in open(f, encoding="utf-8"):
                if not pankti.strip():
                    continue
                x = json.loads(pankti)
                h = chhaap(x)
                if h in dekhe:
                    continue
                dekhe.add(h)
                nayi += f == arpan_file
                o.write(json.dumps(x, ensure_ascii=False) + "\n")
    return nayi                     # अर्पण से कितनी नयी इकाइयाँ आयीं

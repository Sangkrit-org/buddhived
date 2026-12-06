# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 19, 19.3 "ॐ के लिए": ज्ञान-पत्रक, प्रश्नोत्तर और संवाद
# https://github.com/Sangkrit-org/buddhived

"""om_ke_liye.py — 'ॐ के लिए' फ़ाइलों की जाँच"""
import json
import re
import sys

ZAROORI = {"gyan": ["paath"], "prashnottar": ["prashn", "uttar"], "samvad": ["shishya", "shikshak"]}
NIJI = [
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "ईमेल"),
    (re.compile(r"(?<!\d)[6-9]\d{9}(?!\d)"), "मोबाइल"),
    (re.compile(r"(?<!\d)\d{4}\s?\d{4}\s?\d{4}(?!\d)"), "आधार जैसी सङ्ख्या"),
]


def jaancho(file: str) -> list[str]:
    dosh = []
    for n, pankti in enumerate(open(file, encoding="utf-8"), 1):
        if not pankti.strip():
            continue
        try:
            x = json.loads(pankti)
        except json.JSONDecodeError:
            dosh.append(f"पङ्क्ति {n}: JSON ठीक नहीं")
            continue
        prakar = x.get("prakar")
        if prakar not in ZAROORI:
            dosh.append(f"पङ्क्ति {n}: अज्ञात प्रकार {prakar!r}")
            continue
        for k in ZAROORI[prakar] + ["srot"]:
            if not str(x.get(k, "")).strip():
                dosh.append(f"पङ्क्ति {n}: '{k}' खाली है")
        paath = " ".join(str(v) for v in x.values())
        for niyam, naam in NIJI:
            if niyam.search(paath):
                dosh.append(f"पङ्क्ति {n}: सम्भावित निजी जानकारी ({naam})")
    return dosh


if __name__ == "__main__":
    dosh = jaancho(sys.argv[1])
    print("\n".join(dosh) if dosh else "सब ठीक है।")

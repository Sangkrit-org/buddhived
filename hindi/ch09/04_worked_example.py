# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 9, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

import csv
from datetime import date
from pathlib import Path

UDHAAR = Path("udhaar.csv")


def udhaar_jodo(grahak: str, rakam: float, vivaran: str = "") -> str:
    """किसी ग्राहक के खाते में उधार (+) या भुगतान (-) दर्ज करता है।

    Args:
      grahak: ग्राहक का नाम
      rakam: उधार हो तो धनात्मक, भुगतान हो तो ऋणात्मक रकम
      vivaran: छोटा विवरण
    """
    naya = not UDHAAR.exists()
    with open(UDHAAR, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if naya:
            w.writerow(["तिथि", "ग्राहक", "रकम", "विवरण"])
        w.writerow([date.today().isoformat(), grahak, float(rakam), vivaran])
    return f"दर्ज: {grahak} {float(rakam):+.0f}"


def udhaar_baaki() -> str:
    """हर ग्राहक का बाकी उधार, सबसे अधिक पहले।"""
    jod = {}
    with open(UDHAAR, newline="", encoding="utf-8") as f:
        for p in csv.DictReader(f):
            jod[p["ग्राहक"]] = jod.get(p["ग्राहक"], 0) + float(p["रकम"])
    baaki = sorted(((g, r) for g, r in jod.items() if r > 0), key=lambda x: -x[1])
    return "\n".join(f"{g}: {r:.0f} रुपये" for g, r in baaki) or "किसी का उधार बाकी नहीं।"


UDHAAR.unlink(missing_ok=True)
print(udhaar_jodo("रमेश", 450, "चीनी, तेल"))
print(udhaar_jodo("सुरेश", 1200, "राशन"))
print(udhaar_jodo("रमेश", -200, "भुगतान"))
print(udhaar_baaki())

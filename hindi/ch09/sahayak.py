# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 9, 9.2 उपकरण: डॉकस्ट्रिङ्ग वाले सादे फ़ङ्क्शन
# https://github.com/Sangkrit-org/buddhived

import csv
from datetime import date, datetime
from pathlib import Path

GHAR = Path("sahayak_data")
GHAR.mkdir(exist_ok=True)
KAAM = GHAR / "kaam.csv"


def aaj_ki_tithi() -> str:
    """आज की तिथि और समय बताता है।"""
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def kaam_jodo(kaam: str, antim_tithi: str) -> str:
    """काम-सूची में नया काम जोड़ता है।

    Args:
      kaam: काम का छोटा विवरण
      antim_tithi: अन्तिम तिथि, YYYY-MM-DD रूप में
    """
    date.fromisoformat(antim_tithi)                 # ग़लत तिथि पर यहीं एरर
    naya = not KAAM.exists()
    with open(KAAM, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if naya:
            w.writerow(["काम", "अन्तिम_तिथि", "स्थिति"])
        w.writerow([kaam, antim_tithi, "बाकी"])
    return f"जोड़ा गया: {kaam} ({antim_tithi})"


def kaam_suchi() -> str:
    """बाकी कामों की सूची, सबसे पास की तिथि पहले।"""
    if not KAAM.exists():
        return "कोई काम नहीं।"
    with open(KAAM, newline="", encoding="utf-8") as f:
        baaki = [k for k in csv.DictReader(f) if k["स्थिति"] == "बाकी"]
    baaki.sort(key=lambda k: k["अन्तिम_तिथि"])
    return "\n".join(f"{k['काम']} — {k['अन्तिम_तिथि']}" for k in baaki) or "कोई काम बाकी नहीं।"


print(kaam_jodo("बिजली का बिल भरना", "2026-11-20"))
print(kaam_suchi())

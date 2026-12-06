# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 1, 1.7 फ़ाइलें और एरर
# https://github.com/Sangkrit-org/buddhived

import csv
import os
from datetime import date

FILE = "kharch.csv"


def kharch_jodo(mad: str, rakam: float) -> None:
    """आज की तिथि पर एक खर्च CSV फ़ाइल में जोड़ता है।"""
    naya = not os.path.exists(FILE)
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if naya:
            w.writerow(["तिथि", "मद", "रकम"])
        w.writerow([date.today().isoformat(), mad, rakam])


def kul_padho() -> float:
    with open(FILE, newline="", encoding="utf-8") as f:
        return sum(float(p["रकम"]) for p in csv.DictReader(f))


for mad, rakam in [("राशन", "4200"), ("दूध", "सौ"), ("बिजली", "1350")]:
    try:
        kharch_jodo(mad, float(rakam))
    except ValueError:
        print(f"'{rakam}' सङ्ख्या नहीं है, यह पङ्क्ति छोड़ी")

print("कुल:", kul_padho())

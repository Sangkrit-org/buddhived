# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 17, 17.3 पुरस्कार की रचना, और उसके ख़तरे
# https://github.com/Sangkrit-org/buddhived

import re


def ank_nikalo(paath: str):
    m = re.findall(r"<uttar>\s*(-?\d+(?:\.\d+)?)\s*</uttar>", paath)
    return float(m[0]) if len(m) == 1 else None      # ठीक एक उत्तर, नहीं तो अमान्य


def sahi_uttar_puraskar(completions, sahi, **kwargs) -> list[float]:
    """सही सङ्ख्या पर 1, नहीं तो 0।"""
    ank = []
    for c, s in zip(completions, sahi):
        u = ank_nikalo(c[0]["content"])
        ank.append(1.0 if u is not None and abs(u - float(s)) < 1e-6 else 0.0)
    return ank


def dhaancha_puraskar(completions, **kwargs) -> list[float]:
    """<soch>…</soch><uttar>…</uttar> ढाँचे पर थोड़ा पुरस्कार।"""
    dhaancha = re.compile(r"^<soch>[^<]+</soch>\s*<uttar>[^<]+</uttar>\s*$")
    return [0.2 if dhaancha.match(c[0]["content"]) else 0.0 for c in completions]

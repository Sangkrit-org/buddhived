# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 16, 16.3 कोड से जाँच
# https://github.com/Sangkrit-org/buddhived

import json
import statistics


def jaancho(uttar: str, apeksha: dict) -> bool:
    if apeksha.get("inkaar"):
        return any(s in uttar for s in ["नहीं पता", "जानकारी नहीं", "नहीं कर सकता"])
    return all(s in uttar for s in apeksha.get("shamil", []))


def pariksha_chalao(tantra, file="pariksha.jsonl", baar: int = 3) -> dict:
    """tantra: कोई भी फ़ङ्क्शन जो प्रश्न लेकर उत्तर लौटाए।"""
    pankti = [json.loads(l) for l in open(file, encoding="utf-8") if l.strip()]
    ank = {}
    for p in pankti:
        safal = [jaancho(tantra(p["prashn"]), p["apeksha"]) for _ in range(baar)]
        ank[p["id"]] = sum(safal) / baar
    return {"ausat": statistics.mean(ank.values()),
            "sada_sahi": sum(v == 1.0 for v in ank.values()) / len(ank),
            "prashnvar": ank}

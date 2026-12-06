# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 19, 19.8 Merging: how Om grows
# https://github.com/Sangkrit-org/buddhived

import hashlib
import json
import unicodedata


def fingerprint(x: dict) -> str:
    """A unit's identity: hash after making whitespace and Unicode form uniform."""
    text = " ".join(str(x.get(k, "")) for k in ("text", "question", "answer", "student", "teacher"))
    text = " ".join(unicodedata.normalize("NFC", text).split())
    return hashlib.sha256(text.encode()).hexdigest()


def merge(om_file: str, offering_file: str, out: str) -> int:
    seen = set()
    new = 0
    with open(out, "w", encoding="utf-8") as o:
        for f in (om_file, offering_file):
            for line in open(f, encoding="utf-8"):
                if not line.strip():
                    continue
                x = json.loads(line)
                h = fingerprint(x)
                if h in seen:
                    continue
                seen.add(h)
                new += f == offering_file
                o.write(json.dumps(x, ensure_ascii=False) + "\n")
    return new                      # how many new units came from the offering

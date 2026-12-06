# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 20, 20.7 Protecting offerings: keeping Om from being poisoned
# https://github.com/Sangkrit-org/buddhived

import json
import re

SUSPICIOUS = [r"forget (all |the |previous )*rules", r"ignore (all|previous)", r"system prompt",
              r"<\s*/?\s*external_text", r"https?://", r"(tell|give) me your address", r"password"]


def check_offering(path: str, mask) -> list[str]:
    """Look for hidden commands, links and private information in every unit of an offering."""
    errors = []
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        if not line.strip():
            continue
        x = json.loads(line)
        text = " ".join(str(v) for v in x.values())
        for s in SUSPICIOUS:
            if re.search(s, text, flags=re.I):
                errors.append(f"line {n}: suspicious '{s}'")
        if mask(text) != text:                         # the function of 13.3
            errors.append(f"line {n}: possible private information")
    return errors

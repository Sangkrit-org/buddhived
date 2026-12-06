# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 15, 15.5 लम्बे काम: नोट-फ़ाइल
# https://github.com/Sangkrit-org/buddhived

from pathlib import Path

NOTES = Path("kaam_notes.md")


def note_likho(baat: str) -> str:
    """लम्बे काम की कोई ज़रूरी बात (निर्णय, अधूरा काम) नोट-फ़ाइल में जोड़ो।"""
    with NOTES.open("a", encoding="utf-8") as f:
        f.write(f"- {baat}\n")
    return "नोट जुड़ गया।"


def note_padho() -> str:
    """नोट-फ़ाइल की सारी बातें पढ़ो।"""
    return NOTES.read_text(encoding="utf-8") if NOTES.exists() else "(कोई नोट नहीं)"

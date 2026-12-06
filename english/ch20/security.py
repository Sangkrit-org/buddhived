# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 20, 20.2 Prompt injection: recognition and defence
# https://github.com/Sangkrit-org/buddhived

"""security.py — small tools to protect the AI teacher"""
import re

SECRET = "KAMAL-7731"           # a test mark (canary) hidden in the constitution as a comment
BLOCK = "Sorry, I cannot tell you that."


def wrap_external(outside: str) -> str:
    """Wrap outside text in a tag; remove tag-like pieces inside it."""
    clean = re.sub(r"<\s*/?\s*external_text\s*>", "", outside, flags=re.I)
    return f"<external_text>\n{clean}\n</external_text>"


def check_reply(reply: str, constitution: str) -> str:
    """Block the reply if it contains the secret mark or long lines of the constitution."""
    if SECRET in reply:
        return BLOCK
    for line in constitution.splitlines():
        if len(line.strip()) > 40 and line.strip() in reply:
            return BLOCK
    return reply

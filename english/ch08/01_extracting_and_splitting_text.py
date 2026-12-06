# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 8, 8.2 Extracting and splitting text
# https://github.com/Sangkrit-org/buddhived

def paragraph_chunks(text: str, limit: int = 600) -> list[str]:
    """Joins paragraphs into passages of about `limit` characters."""
    chunks, current = [], ""
    for para in [a.strip() for a in text.split("\n\n") if a.strip()]:
        if current and len(current) + len(para) > limit:
            chunks.append(current)
            current = current[-100:]            # carry the end of the last passage along
        current = (current + "\n\n" + para).strip()
    if current:
        chunks.append(current)
    return chunks


text = "The electricity bill must be paid by the 20th of every month.\n\nThe milkman comes at 6 in the morning.\n\n" * 20
pieces = paragraph_chunks(text)
print(len(pieces), "passages; the first:", len(pieces[0]), "characters")

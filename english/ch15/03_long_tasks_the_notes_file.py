# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 15, 15.5 Long tasks: the notes file
# https://github.com/Sangkrit-org/buddhived

from pathlib import Path

NOTES = Path("task_notes.md")


def write_note(note: str) -> str:
    """Add an important point of a long task (a decision, unfinished work) to the notes file."""
    with NOTES.open("a", encoding="utf-8") as f:
        f.write(f"- {note}\n")
    return "Note added."


def read_notes() -> str:
    """Read everything in the notes file."""
    return NOTES.read_text(encoding="utf-8") if NOTES.exists() else "(no notes)"

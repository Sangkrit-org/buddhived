# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 15, 15.7 When a person should step in
# https://github.com/Sangkrit-org/buddhived

def hand_to_human(task: str, reason: str, so_far: str) -> str:
    """If the agent cannot decide by itself, hand over to a person with the full context."""
    message = f"A person is needed\nTask: {task}\nReason: {reason}\nSo far: {so_far}"
    with open("handed_over.txt", "a", encoding="utf-8") as f:
        f.write(message + "\n\n")
    return "The task has been handed to a person. Do not go further until there is a reply."

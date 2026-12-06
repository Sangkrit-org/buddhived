# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 14, 14.7 Shape your own new assistant
# https://github.com/Sangkrit-org/buddhived

# Add these lines to assistant.py.

MARKS_FILE = DATA / "marks.csv"

def add_marks(name: str, subject: str, marks: float) -> str:
    """Records a child's exam marks in a subject.

    Args:
      name: the child's name
      subject: the subject, such as mathematics
      marks: the marks obtained (out of 100)
    """
    _append(MARKS_FILE, ["date", "name", "subject", "marks"], [date.today().isoformat(), name, subject, float(marks)])
    return f"Recorded: {name}, {subject}, {marks}"

TOOLS["add_marks"] = add_marks

PERSONAS["teacher"] = {
    "name": "Teacher",
    "job": "You are the home teacher. Record the children's marks, and make practice questions for weak subjects and keep them in a file.",
    "tools": ["today", "add_marks", "write_file", "remember"],
}

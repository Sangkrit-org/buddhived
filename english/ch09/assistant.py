# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 9, 9.2 Tools: plain functions with docstrings
# https://github.com/Sangkrit-org/buddhived

import csv
from datetime import date, datetime
from pathlib import Path

DATA = Path("assistant_data")
DATA.mkdir(exist_ok=True)
TASKS = DATA / "tasks.csv"


def today() -> str:
    """Gives today's date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def add_task(task: str, due_date: str) -> str:
    """Adds a new task to the task list.

    Args:
      task: a short description of the task
      due_date: the due date, in YYYY-MM-DD form
    """
    date.fromisoformat(due_date)                 # an error here for a wrong date
    new = not TASKS.exists()
    with open(TASKS, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["task", "due_date", "status"])
        w.writerow([task, due_date, "pending"])
    return f"Added: {task} ({due_date})"


def task_list() -> str:
    """The list of pending tasks, nearest date first."""
    if not TASKS.exists():
        return "No tasks."
    with open(TASKS, newline="", encoding="utf-8") as f:
        pending = [t for t in csv.DictReader(f) if t["status"] == "pending"]
    pending.sort(key=lambda t: t["due_date"])
    return "\n".join(f"{t['task']} — {t['due_date']}" for t in pending) or "No tasks pending."


print(add_task("Pay the electricity bill", "2026-11-20"))
print(task_list())

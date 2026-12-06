# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 14, 14.6 Hand it over: an automatic daily summary every morning
# https://github.com/Sangkrit-org/buddhived

"""A task that runs automatically every morning (Chapter 14)

It runs without asking you, so it has only read-only tools.
Result: assistant_data/work/daily_YYYY-MM-DD.md
"""
from datetime import date

import ollama

from assistant import MODEL, WORK, expense_summary, task_list

day = date.today()
tasks = task_list()
spending = expense_summary(day.strftime("%Y-%m"))

prompt = f"""Today is {day.isoformat()}. Below are my pending task list and this month's expenses.
Write a short daily summary in three parts:
1. Urgent tasks for today and tomorrow (past-due ones at the very top, marked "late")
2. This month's spending in one line
3. One small suggestion for today
Use only the information given below.

Task list:
{tasks}

Expenses:
{spending}"""

r = ollama.chat(model=MODEL, messages=[{"role": "user", "content": prompt}], think=False)
file = WORK / f"daily_{day.isoformat()}.md"
file.write_text(f"# Daily summary, {day.isoformat()}\n\n{r.message.content}\n", encoding="utf-8")
print("summary written:", file)

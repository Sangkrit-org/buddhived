# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 9, 9.7 Hand it over: automatic daily tasks
# https://github.com/Sangkrit-org/buddhived

# daily_summary.py
from datetime import date
import ollama
from assistant import DATA, task_list          # keep the functions of 9.2 in assistant.py

today_str = date.today().isoformat()
prompt = (f"Today is {today_str}. Below are the pending tasks. Put the urgent ones for today and tomorrow on top, "
          f"mark past-due ones as 'late', and end with one short suggestion.\n\n{task_list()}")
r = ollama.chat(model="qwen3:8b", messages=[{"role": "user", "content": prompt}], think=False)
(DATA / f"daily_{today_str}.md").write_text(r.message.content, encoding="utf-8")

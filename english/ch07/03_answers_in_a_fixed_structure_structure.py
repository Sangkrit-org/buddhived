# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 7, 7.5 Answers in a fixed structure (structured output)
# https://github.com/Sangkrit-org/buddhived

import ollama
from pydantic import BaseModel


class Expense(BaseModel):
    item: str
    amount: float
    date: str          # YYYY-MM-DD


message = "Yesterday, 17 November 2026, milk worth 450 rupees and vegetables worth 120 came"
r = ollama.chat(
    model="qwen3:8b",
    messages=[{"role": "user", "content": f"Extract the first expense from this sentence: {message}"}],
    format=Expense.model_json_schema(),
    think=False,
)
e = Expense.model_validate_json(r.message.content)
print(e.item, e.amount, e.date)

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 1, 1.7 Files and errors
# https://github.com/Sangkrit-org/buddhived

import csv
import os
from datetime import date

FILE = "expenses.csv"


def add_expense(item: str, amount: float) -> None:
    """Adds one expense, dated today, to a CSV file."""
    new = not os.path.exists(FILE)
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "item", "amount"])
        w.writerow([date.today().isoformat(), item, amount])


def read_total() -> float:
    with open(FILE, newline="", encoding="utf-8") as f:
        return sum(float(row["amount"]) for row in csv.DictReader(f))


for item, amount in [("ration", "4200"), ("milk", "hundred"), ("electricity", "1350")]:
    try:
        add_expense(item, float(amount))
    except ValueError:
        print(f"'{amount}' is not a number, row skipped")

print("Total:", read_total())

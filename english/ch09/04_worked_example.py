# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 9, Worked example
# https://github.com/Sangkrit-org/buddhived

import csv
from datetime import date
from pathlib import Path

LEDGER = Path("credit.csv")


def add_credit(customer: str, amount: float, note: str = "") -> str:
    """Records credit (+) or a payment (-) in a customer's account.

    Args:
      customer: the customer's name
      amount: positive for credit, negative for a payment
      note: a short note
    """
    new = not LEDGER.exists()
    with open(LEDGER, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date", "customer", "amount", "note"])
        w.writerow([date.today().isoformat(), customer, float(amount), note])
    return f"Recorded: {customer} {float(amount):+.0f}"


def credit_due() -> str:
    """Each customer's outstanding credit, largest first."""
    totals = {}
    with open(LEDGER, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            totals[row["customer"]] = totals.get(row["customer"], 0) + float(row["amount"])
    due = sorted(((c, a) for c, a in totals.items() if a > 0), key=lambda x: -x[1])
    return "\n".join(f"{c}: {a:.0f} rupees" for c, a in due) or "No credit outstanding."


LEDGER.unlink(missing_ok=True)
print(add_credit("Ramesh", 450, "sugar, oil"))
print(add_credit("Suresh", 1200, "ration"))
print(add_credit("Ramesh", -200, "payment"))
print(credit_due())

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 14, Worked example
# https://github.com/Sangkrit-org/buddhived

# Add these lines to assistant.py.

SALES_FILE = DATA / "sales.csv"

def add_sale(item: str, qty: float, rate: float) -> str:
    """Records one of today's sales.

    Args:
      item: the name of the item sold
      qty: how much was sold
      rate: the rate for one unit, in rupees
    """
    qty, rate = float(qty), float(rate)
    if qty <= 0 or rate <= 0:
        return "Quantity and rate must be greater than zero."
    _append(SALES_FILE, ["date", "item", "qty", "rate", "amount"],
            [date.today().isoformat(), item, qty, rate, qty * rate])
    return f"Recorded: {item} {qty:g} × {rate:g} = {qty * rate:.0f} rupees"


def sales_summary(period: str) -> str:
    """Gives the sales of a day or a month, by item and in total.

    Args:
      period: a day YYYY-MM-DD or a month YYYY-MM
    """
    totals = {}
    for s in _read(SALES_FILE):
        if s["date"].startswith(period):
            totals[s["item"]] = totals.get(s["item"], 0) + float(s["amount"])
    if not totals:
        return f"No sales are recorded for {period}."
    lines = [f"{i}: {a:.0f}" for i, a in sorted(totals.items(), key=lambda x: -x[1])]
    return "\n".join(lines) + f"\nTotal sales: {sum(totals.values()):.0f} rupees"


TOOLS["add_sale"] = add_sale
TOOLS["sales_summary"] = sales_summary
NO_ASK.add("sales_summary")

PERSONAS["shop"] = {
    "name": "Shop assistant",
    "job": "You are this shop's assistant. Record sales, report the day's and month's accounts, and write drafts of notices or offers for customers into files.",
    "tools": ["today", "add_sale", "sales_summary", "add_expense", "expense_summary", "write_file"],
}

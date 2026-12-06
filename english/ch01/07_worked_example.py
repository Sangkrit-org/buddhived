# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 1, Worked example
# https://github.com/Sangkrit-org/buddhived

# milk for each day (litres); None = no milk came that day
milk = [2, 2, 1.5, None, 2, 2, 2.5, 2, None, 2, 1.5, 2, 2, 2, 2]
RATE = 64                        # rupees per litre


def bill(daily_milk: list, rate: float) -> dict:
    """Returns the month's milk, the days off, and the bill."""
    came = [l for l in daily_milk if l is not None]
    days_off = [i + 1 for i, l in enumerate(daily_milk) if l is None]
    total = sum(came)
    return {"total_litres": total, "days_off": days_off, "bill": round(total * rate)}


b = bill(milk, RATE)
print(b)
assert b["total_litres"] == 25.5 and b["bill"] == 1632
print(f"Pay the milkman {b['bill']} rupees; no milk came on {len(b['days_off'])} days.")

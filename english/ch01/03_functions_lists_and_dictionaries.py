# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 1, 1.5 Functions, lists and dictionaries
# https://github.com/Sangkrit-org/buddhived

def total_spent(expenses: dict) -> float:
    """Adds up all the expenses in a dictionary and returns the total."""
    return sum(expenses.values())


expenses = {"ration": 4200, "electricity": 1350, "milk": 1800, "books": 650}
print("Total spent:", total_spent(expenses))                 # 8000
print("Largest expense:", max(expenses, key=expenses.get))   # ration

# list comprehension: a new list in one line
big = [item for item, amount in expenses.items() if amount > 1000]
print(big)                                    # ['ration', 'electricity', 'milk']

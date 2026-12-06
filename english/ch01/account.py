# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 1, 1.6 Classes: data and actions together
# https://github.com/Sangkrit-org/buddhived

class Account:
    """One person's ledger account."""

    def __init__(self, name: str):
        self.name = name
        self.balance = 0.0

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount


a = Account("Sita")
a.deposit(500)
a.withdraw(120)
print(a.name, a.balance)        # Sita 380.0

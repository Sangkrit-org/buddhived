# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 1, 1.9 Tests: trust in your code
# https://github.com/Sangkrit-org/buddhived

import pytest
from account import Account


def test_deposit_and_withdraw():
    a = Account("Ram")
    a.deposit(100)
    a.withdraw(40)
    assert a.balance == 60


def test_overdraw_not_allowed():
    a = Account("Ram")
    with pytest.raises(ValueError):
        a.withdraw(10)

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 3, 3.6 SQL: the language for asking data questions
# https://github.com/Sangkrit-org/buddhived

import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE sales (item TEXT, qty REAL, rate REAL)")
con.executemany("INSERT INTO sales VALUES (?, ?, ?)",
                [("sugar", 2, 45), ("dal", 1.5, 120), ("sugar", 1, 45)])
for row in con.execute(
        "SELECT item, SUM(qty * rate) AS amount FROM sales GROUP BY item ORDER BY amount DESC"):
    print(row)

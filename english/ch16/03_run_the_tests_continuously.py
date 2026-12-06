# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 16, 16.7 Run the tests continuously
# https://github.com/Sangkrit-org/buddhived

import csv
from datetime import date


def record_score(result: dict, model: str, file="score_history.csv"):
    with open(file, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([date.today().isoformat(), model,
                                round(result["mean"], 3), round(result["always_right"], 3)])


def stop_regression(new: float, old: float, margin: float = 0.02):
    assert new >= old - margin, f"Score fell: from {old:.2f} to {new:.2f}. Stop the change!"

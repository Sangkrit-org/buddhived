# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 11, Worked example
# https://github.com/Sangkrit-org/buddhived

import json
from datetime import date
from pydantic import BaseModel, ValidationError, field_validator


class Receipt(BaseModel):
    shop: str
    date: str
    total: float

    @field_validator("date")
    @classmethod
    def date_ok(cls, v):
        date.fromisoformat(v)                   # an error if not YYYY-MM-DD
        return v

    @field_validator("total")
    @classmethod
    def total_ok(cls, v):
        if not 0 < v < 100000:
            raise ValueError("unusual amount, a person should check")
        return v


# three answers from a vision model (for the example)
answers = ['{"shop": "Sharma Grocery", "date": "2026-11-14", "total": 842}',
           '{"shop": "Gupta Pharmacy", "date": "14/11/2026", "total": 315}',
           '{"shop": "Ram Sweets", "date": "2026-11-15", "total": 4200000}']
for a in answers:
    try:
        r = Receipt.model_validate_json(a)
        print("accepted:", r.shop, r.date, r.total)
    except ValidationError as e:
        print("a person should check:", json.loads(a)["shop"], "->", e.errors()[0]["msg"])

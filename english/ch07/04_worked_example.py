# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 7, Worked example
# https://github.com/Sangkrit-org/buddhived

import json
from pydantic import BaseModel, ValidationError


class Item(BaseModel):
    name: str
    qty: float
    unit: str            # kg, litre, packet


class Order(BaseModel):
    customer: str
    items: list[Item]


def extract_order(message: str, model_reply, attempts: int = 3) -> Order:
    """Gets a structured answer from the model; if the structure is wrong, explains and asks again."""
    prompt = f"Extract the order from this message, as JSON only: {message}"
    for _ in range(attempts):
        reply = model_reply(prompt)
        try:
            return Order.model_validate_json(reply)
        except ValidationError as e:
            prompt += f"\nThe last answer had the wrong structure ({e.errors()[0]['type']}); give JSON only, again."
    raise ValueError("No correct structure from the model; a person should look at the order.")


# a fake model for practice: incomplete the first time, correct the second
replies = iter(['{"customer": "Ramesh"}',
                json.dumps({"customer": "Ramesh", "items": [{"name": "sugar", "qty": 2, "unit": "kg"},
                                                            {"name": "oil", "qty": 1, "unit": "litre"}]})])
o = extract_order("Ramesh: please send 2 kg sugar and 1 litre oil", lambda p: next(replies))
for it in o.items:
    print(o.customer, it.name, it.qty, it.unit)

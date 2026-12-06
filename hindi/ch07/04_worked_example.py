# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 7, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

import json
from pydantic import BaseModel, ValidationError


class Vastu(BaseModel):
    naam: str
    matra: float
    ikai: str            # किलो, लीटर, पैकेट


class Order(BaseModel):
    grahak: str
    vastuen: list[Vastu]


def order_nikaalo(sandesh: str, model_uttar, koshish: int = 3) -> Order:
    """मॉडल से ढाँचे में उत्तर लेता है; ढाँचा न मिले तो भूल बताकर दोबारा पूछता है।"""
    prashn = f"इस सन्देश से ऑर्डर निकालो, केवल JSON में: {sandesh}"
    for _ in range(koshish):
        uttar = model_uttar(prashn)
        try:
            return Order.model_validate_json(uttar)
        except ValidationError as e:
            prashn += f"\nपिछला उत्तर ग़लत ढाँचे में था ({e.errors()[0]['type']}); फिर से केवल JSON दो।"
    raise ValueError("मॉडल से सही ढाँचा नहीं मिला; ऑर्डर मनुष्य देखे।")


# अभ्यास के लिए नक़ली मॉडल: पहली बार अधूरा उत्तर, दूसरी बार सही
uttar_suchi = iter(['{"grahak": "रमेश"}',
                    json.dumps({"grahak": "रमेश", "vastuen": [{"naam": "चीनी", "matra": 2, "ikai": "किलो"},
                                                              {"naam": "तेल", "matra": 1, "ikai": "लीटर"}]},
                               ensure_ascii=False)])
o = order_nikaalo("रमेश जी: 2 किलो चीनी और 1 लीटर तेल भेज दीजिए", lambda p: next(uttar_suchi))
for v in o.vastuen:
    print(o.grahak, v.naam, v.matra, v.ikai)

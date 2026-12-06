# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 11, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

import json
from datetime import date
from pydantic import BaseModel, ValidationError, field_validator


class Raseed(BaseModel):
    dukan: str
    tithi: str
    kul: float

    @field_validator("tithi")
    @classmethod
    def tithi_sahi(cls, v):
        date.fromisoformat(v)                   # YYYY-MM-DD न हो तो भूल
        return v

    @field_validator("kul")
    @classmethod
    def kul_sahi(cls, v):
        if not 0 < v < 100000:
            raise ValueError("रकम असामान्य है, मनुष्य जाँचे")
        return v


# vision मॉडल के तीन उत्तर (उदाहरण के लिए)
uttar = ['{"dukan": "शर्मा किराना", "tithi": "2026-11-14", "kul": 842}',
         '{"dukan": "गुप्ता दवाखाना", "tithi": "14/11/2026", "kul": 315}',
         '{"dukan": "राम मिष्ठान्न", "tithi": "2026-11-15", "kul": 4200000}']
for u in uttar:
    try:
        r = Raseed.model_validate_json(u)
        print("स्वीकार:", r.dukan, r.tithi, r.kul)
    except ValidationError as e:
        print("मनुष्य जाँचे:", json.loads(u)["dukan"], "→", e.errors()[0]["msg"])

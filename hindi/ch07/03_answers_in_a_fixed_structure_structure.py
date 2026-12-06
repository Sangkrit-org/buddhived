# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 7, 7.5 पक्के ढाँचे में उत्तर (structured output)
# https://github.com/Sangkrit-org/buddhived

import ollama
from pydantic import BaseModel


class Kharch(BaseModel):
    mad: str
    rakam: float
    tithi: str          # YYYY-MM-DD


sandesh = "कल 17 नवम्बर 2026 को 450 रुपये का दूध और 120 की सब्ज़ी आई"
r = ollama.chat(
    model="qwen3:8b",
    messages=[{"role": "user", "content": f"इस वाक्य से पहला खर्च निकालो: {sandesh}"}],
    format=Kharch.model_json_schema(),
    think=False,
)
k = Kharch.model_validate_json(r.message.content)
print(k.mad, k.rakam, k.tithi)

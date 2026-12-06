# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 11, 11.7 वास्तविक-समय वाणी-सहायक
# https://github.com/Sangkrit-org/buddhived

import re

import ollama


def vakya_dhara(prashn: str, model: str = "qwen3:8b"):
    """LLM के उत्तर को पूरे वाक्यों में, बनते-बनते लौटाता है।"""
    bafar = ""
    for tukda in ollama.chat(model=model, stream=True, think=False,
                             messages=[{"role": "user", "content": prashn}]):
        bafar += tukda["message"]["content"]
        while (m := re.search(r"[।?!.]\s", bafar)):
            yield bafar[:m.end()].strip()
            bafar = bafar[m.end():]
    if bafar.strip():
        yield bafar.strip()


for vakya in vakya_dhara("बारिश क्यों होती है? तीन वाक्यों में बताओ।"):
    print("बोलो:", vakya)        # यहाँ 11.4 का TTS हर वाक्य तुरन्त बोलेगा

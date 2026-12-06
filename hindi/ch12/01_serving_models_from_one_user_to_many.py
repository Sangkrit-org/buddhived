# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 12, 12.9 मॉडल परोसना: एक से अनेक उपयोगकर्ता
# https://github.com/Sangkrit-org/buddhived

import time
from concurrent.futures import ThreadPoolExecutor

from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="sthaniya")
# Ollama के लिए: base_url="http://localhost:11434/v1", model="qwen3:8b"


def poochho(prashn: str) -> int:
    r = client.chat.completions.create(
        model="Qwen/Qwen3-8B", max_tokens=200,
        messages=[{"role": "user", "content": prashn}])
    return r.usage.completion_tokens


prashn = [f"{n} का पहाड़ा 1 से 5 तक लिखो।" for n in range(2, 34)]   # 32 प्रश्न एक साथ
t = time.perf_counter()
with ThreadPoolExecutor(max_workers=32) as ex:
    tokens = sum(ex.map(poochho, prashn))
samay = time.perf_counter() - t
print(f"{len(prashn)} अनुरोध, {tokens} टोकन, {samay:.1f} सेकण्ड, {tokens / samay:.0f} टोकन/सेकण्ड")

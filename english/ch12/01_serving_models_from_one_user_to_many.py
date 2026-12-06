# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 12, 12.9 Serving models: from one user to many
# https://github.com/Sangkrit-org/buddhived

import time
from concurrent.futures import ThreadPoolExecutor

from openai import OpenAI

client = OpenAI(base_url="http://localhost:8000/v1", api_key="local")
# for Ollama: base_url="http://localhost:11434/v1", model="qwen3:8b"


def ask(question: str) -> int:
    r = client.chat.completions.create(
        model="Qwen/Qwen3-8B", max_tokens=200,
        messages=[{"role": "user", "content": question}])
    return r.usage.completion_tokens


questions = [f"Write the {n} times table from 1 to 5." for n in range(2, 34)]   # 32 questions at once
t = time.perf_counter()
with ThreadPoolExecutor(max_workers=32) as ex:
    tokens = sum(ex.map(ask, questions))
elapsed = time.perf_counter() - t
print(f"{len(questions)} requests, {tokens} tokens, {elapsed:.1f} seconds, {tokens / elapsed:.0f} tokens/second")

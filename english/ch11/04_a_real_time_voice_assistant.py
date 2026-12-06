# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 11, 11.7 A real-time voice assistant
# https://github.com/Sangkrit-org/buddhived

import re

import ollama


def sentence_stream(question: str, model: str = "qwen3:8b"):
    """Returns the LLM's answer in whole sentences, as they are formed."""
    buffer = ""
    for piece in ollama.chat(model=model, stream=True, think=False,
                             messages=[{"role": "user", "content": question}]):
        buffer += piece["message"]["content"]
        while (m := re.search(r"[।?!.]\s", buffer)):
            yield buffer[:m.end()].strip()
            buffer = buffer[m.end():]
    if buffer.strip():
        yield buffer.strip()


for sentence in sentence_stream("Why does it rain? Explain in three sentences."):
    print("say:", sentence)        # here the TTS of 11.4 would speak each sentence at once

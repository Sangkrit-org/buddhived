# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 7, 7.2 On your own computer with Ollama
# https://github.com/Sangkrit-org/buddhived

import ollama

MODEL = "qwen3:8b"
chat = [{"role": "system", "content": "You are a polite assistant. Give short answers in simple English."}]

while True:
    question = input("\nYou: ").strip()
    if question in ("quit", "exit"):
        break
    chat.append({"role": "user", "content": question})
    r = ollama.chat(model=MODEL, messages=chat, think=False)
    print("Assistant:", r.message.content)
    chat.append({"role": "assistant", "content": r.message.content})

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 17, 17.1 Time to think
# https://github.com/Sangkrit-org/buddhived

import ollama

question = ("A shopkeeper sells 3 kg of rice at 52 rupees a kg and 2 kg of dal at 110 rupees a kg. "
            "The customer gives a 500-rupee note. How much change is due?")
for think in (False, True):
    r = ollama.chat(model="qwen3:8b", think=think,
                    messages=[{"role": "user", "content": question}])
    if think:
        print("thinking:", r.message.thinking[:300], "…")
    print("answer:", r.message.content, "\n")

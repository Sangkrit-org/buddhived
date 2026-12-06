# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 11, 11.2 Understanding pictures
# https://github.com/Sangkrit-org/buddhived

import ollama

# first: ollama pull gemma4:e4b   (or another vision-capable model)
r = ollama.chat(
    model="gemma4:e4b",
    messages=[{"role": "user",
               "content": "What signs of disease are visible on this leaf? If you are not sure, say so plainly.",
               "images": ["leaf.jpg"]}],
)
print(r.message.content)

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 7, 7.2 Ollama से अपने कम्प्यूटर पर
# https://github.com/Sangkrit-org/buddhived

import ollama

MODEL = "qwen3:8b"
baatcheet = [{"role": "system", "content": "तुम एक विनम्र सहायक हो। सरल हिन्दी में छोटे उत्तर दो।"}]

while True:
    prashn = input("\nतुम: ").strip()
    if prashn in ("बाहर", "exit"):
        break
    baatcheet.append({"role": "user", "content": prashn})
    r = ollama.chat(model=MODEL, messages=baatcheet, think=False)
    print("सहायक:", r.message.content)
    baatcheet.append({"role": "assistant", "content": r.message.content})

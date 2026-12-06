# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 17, 17.1 सोचने का समय
# https://github.com/Sangkrit-org/buddhived

import ollama

prashn = ("एक दुकानदार 3 किलो चावल 52 रुपये किलो और 2 किलो दाल 110 रुपये किलो बेचता है। "
          "ग्राहक 500 का नोट देता है। कितने रुपये लौटाने होंगे?")
for soche in (False, True):
    r = ollama.chat(model="qwen3:8b", think=soche,
                    messages=[{"role": "user", "content": prashn}])
    if soche:
        print("सोच:", r.message.thinking[:300], "…")
    print("उत्तर:", r.message.content, "\n")

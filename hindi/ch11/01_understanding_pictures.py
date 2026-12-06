# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 11, 11.2 चित्र समझना
# https://github.com/Sangkrit-org/buddhived

import ollama

# पहले: ollama pull gemma4:e4b   (या कोई और vision-समर्थ मॉडल)
r = ollama.chat(
    model="gemma4:e4b",
    messages=[{"role": "user",
               "content": "इस पत्ते में कौन-से रोग के लक्षण दिखते हैं? पक्का न हो तो साफ़ कहो।",
               "images": ["patta.jpg"]}],
)
print(r.message.content)

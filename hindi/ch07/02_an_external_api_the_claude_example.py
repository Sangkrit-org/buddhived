# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 7, 7.3 बाहरी API: Claude का उदाहरण
# https://github.com/Sangkrit-org/buddhived

import anthropic

client = anthropic.Anthropic()          # कुञ्जी ANTHROPIC_API_KEY से अपने-आप लेता है
uttar = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=500,
    system="तुम ग्रामीण दुकानदारों के लिए सरल हिन्दी में लिखने वाले सहायक हो।",
    messages=[{"role": "user", "content": "दिवाली की छूट की सूचना तीन पङ्क्तियों में लिखो।"}],
)
print(uttar.content[0].text)
print("टोकन:", uttar.usage.input_tokens, "+", uttar.usage.output_tokens)

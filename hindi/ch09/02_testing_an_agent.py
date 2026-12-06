# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 9, 9.9 एजेण्ट की परख
# https://github.com/Sangkrit-org/buddhived

# यह 01_testing_an_agent.py के आगे का कोड है: इसे 01_testing_an_agent.py के साथ एक ही सत्र में चलाएँ (नोटबुक में यही होता है)।

def asli_kadam(prashn):
    r = ollama.chat(model=MODEL, think=False, tools=list(UPKARAN.values()),
                    messages=[{"role": "system", "content": NIYAM},
                              {"role": "user", "content": prashn}])
    if not r.message.tool_calls:
        return None, {}
    tc = r.message.tool_calls[0]
    return tc.function.name, dict(tc.function.arguments or {})


ank, report = parkho(asli_kadam, PARIKSHA)
print("\n".join(report), f"\nकुल अङ्क: {ank:.0%}")

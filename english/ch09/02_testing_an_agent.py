# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 9, 9.9 Testing an agent
# https://github.com/Sangkrit-org/buddhived

# Continues 01_testing_an_agent.py: run it in the same session as 01_testing_an_agent.py (the notebook does this).

def real_step(question):
    r = ollama.chat(model=MODEL, think=False, tools=list(TOOLS.values()),
                    messages=[{"role": "system", "content": RULES},
                              {"role": "user", "content": question}])
    if not r.message.tool_calls:
        return None, {}
    tc = r.message.tool_calls[0]
    return tc.function.name, dict(tc.function.arguments or {})


score, report = test_agent(real_step, TESTS)
print("\n".join(report), f"\nTotal score: {score:.0%}")

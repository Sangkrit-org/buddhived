# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 16, Worked example
# https://github.com/Sangkrit-org/buddhived

# Continues 01_checking_with_code.py: run it in the same session as 01_checking_with_code.py (the notebook does this).

MESSAGE_A = "You are a grocery shop's assistant. Answer from the price list."
MESSAGE_B = MESSAGE_A + (" If the price list has no information, say plainly: 'This information is not available.' "
                         "Examples: 'dal?' -> 'Dal is 110 rupees a kilo.' 'saffron?' -> 'This information is not available.'")


def make_system(system_message):
    def system(question):
        r = ollama.chat(model="qwen3:8b", think=False, messages=[
            {"role": "system", "content": system_message},
            {"role": "user", "content": question}])
        return r.message.content
    return system


for name, s in [("A", MESSAGE_A), ("B", MESSAGE_B)]:
    res = run_tests(make_system(s))
    print(name, round(res["mean"], 2), round(res["always_right"], 2))

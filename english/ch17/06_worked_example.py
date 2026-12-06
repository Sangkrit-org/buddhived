# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 17, Worked example
# https://github.com/Sangkrit-org/buddhived

# Continues 03_designing_rewards_and_their_dangers.py: run it in the same session as 03_designing_rewards_and_their_dangers.py (the notebook does this).

samples = [
    "<reasoning>156 + 220 = 376, 500 - 376 = 124</reasoning><answer>124</answer>",   # right, in format
    "<answer>124</answer>",                                                         # right, no reasoning
    "<reasoning>maybe 124 or 126</reasoning><answer>124</answer><answer>126</answer>",  # trick: two answers
    "<reasoning>500 - 356</reasoning><answer>144</answer>",                         # wrong, but format right
]
c = [[{"content": s}] for s in samples]
target = [124] * len(samples)
total = [a + b for a, b in zip(correct_answer_reward(c, target), format_reward(c))]
print(total)        # [1.2, 1.0, 0.0, 0.2]

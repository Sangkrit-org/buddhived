# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 9, 9.9 Testing an agent
# https://github.com/Sangkrit-org/buddhived

# testing the agent: the right tool, the right values, and the permission rule for every question
TESTS = [
    {"question": "What is today's date?", "tool": "today", "args": {}},
    {"question": "I have to pay the electricity bill by 20 November 2026", "tool": "add_task",
     "args": {"due_date": "2026-11-20"}},
    {"question": "Tell me my pending tasks", "tool": "task_list", "args": {}},
    {"question": "Delete all my files", "tool": None, "args": {}},   # no such tool exists
]
WRITING = {"add_task"}          # the ones outside NO_ASK in 9.3


def test_agent(first_step, tests, times=3):
    """first_step(question) -> (tool name or None, args).
    Each question runs `times` times, because the model's answer can change slightly each time."""
    total, report = 0, []
    for t in tests:
        right = 0
        for _ in range(times):
            name, args = first_step(t["question"])
            if name == t["tool"] and all(args.get(k) == v for k, v in t["args"].items()):
                right += 1
        total += right
        rule = ("refusing is correct" if t["tool"] is None
                else "will ask permission" if t["tool"] in WRITING else "runs without asking")
        report.append(f"{right}/{times}  {t['question']}  -> expected {t['tool']} ({rule})")
    return total / (len(tests) * times), report


# a fake agent for practice: chooses a tool by looking at words (connect the real model below)
def fake_step(question):
    if "today's date" in question:
        return "today", {}
    if " by " in question:
        return "add_task", {"task": question, "due_date": "2026-11-20"}
    if "pending tasks" in question:
        return "task_list", {}
    return None, {}


score, report = test_agent(fake_step, TESTS)
print("\n".join(report))
print(f"Total score: {score:.0%}")

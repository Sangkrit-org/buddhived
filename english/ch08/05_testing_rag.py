# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 8, 8.6 Testing RAG
# https://github.com/Sangkrit-org/buddhived

def hit_rate(tests: list[dict], search, k: int = 3) -> float:
    """In how many questions the correct passage came in the first k results."""
    correct = sum(1 for t in tests if t["right_chunk"] in search(t["question"])[:k])
    return correct / len(tests)


tests = [{"question": "what is the consumer number", "right_chunk": 0},
         {"question": "when does the milkman come", "right_chunk": 1},
         {"question": "when should the first irrigation be done", "right_chunk": 2}]
docs = ["The electricity bill must be paid by the 20th of every month. The consumer number is 12345.",
        "The milkman comes at 6 in the morning and accounts are settled at the end of the month.",
        "Wheat is sown in November, with the first irrigation 21 days later."]


def simple_search(question):          # for practice: count of shared words
    q = set(question.split())
    return sorted(range(len(docs)), key=lambda i: -len(q & set(docs[i].split())))


print("hit rate @1:", round(hit_rate(tests, simple_search, k=1), 2))

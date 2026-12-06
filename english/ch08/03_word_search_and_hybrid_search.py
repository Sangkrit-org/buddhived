# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 8, 8.4 Word search and hybrid search
# https://github.com/Sangkrit-org/buddhived

import math
from collections import Counter


def words(p: str) -> list[str]:
    return [w.strip(".,?!:;\"'()").lower() for w in p.split() if w.strip(".,?!:;\"'()")]


def bm25(question: str, docs: list[str], k1: float = 1.5, b: float = 0.75) -> list[float]:
    """The well-known BM25 word search: matches of rare words are worth more."""
    D = [words(d) for d in docs]
    avg = sum(map(len, D)) / len(D)
    df = Counter(w for d in D for w in set(d))
    scores = []
    for d in D:
        tf = Counter(d)
        s = 0.0
        for w in words(question):
            if w in tf:
                idf = math.log(1 + (len(D) - df[w] + 0.5) / (df[w] + 0.5))
                s += idf * tf[w] * (k1 + 1) / (tf[w] + k1 * (1 - b + b * len(d) / avg))
        scores.append(s)
    return scores


def rrf(rankings: list[list[int]], k: int = 60) -> list[int]:
    """Reciprocal Rank Fusion: merges the orders of several searches into one."""
    score = Counter()
    for ranking in rankings:
        for place, i in enumerate(ranking):
            score[i] += 1 / (k + place + 1)
    return [i for i, _ in score.most_common()]


docs = ["The electricity bill must be paid by the 20th of every month. The consumer number is 12345.",
        "The milkman comes at 6 in the morning and accounts are settled at the end of the month.",
        "Wheat is sown in November, with the first irrigation 21 days later."]
s = bm25("what is the consumer number", docs)
word_order = sorted(range(len(docs)), key=lambda i: -s[i])
meaning_order = [1, 0, 2]                   # suppose meaning search gave this order
print("word search:", word_order, "hybrid:", rrf([word_order, meaning_order]))

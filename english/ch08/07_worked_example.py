# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 8, Worked example
# https://github.com/Sangkrit-org/buddhived

import math
from collections import Counter

docs = ["The school opens at 8 in the morning and closes at 2 in the afternoon.",
        "Fees must be paid by the 10th of each quarter. A late fee of 50 rupees applies.",
        "The Class 9 uniform is a blue shirt and grey trousers.",
        "The library lends a book for 14 days; a lost book must be paid for.",
        "The parent-teacher meeting is held on the second Saturday of every month."]
tests = [("by when must fees be paid", 1), ("how much is the late fee", 1), ("when is the meeting held", 4),
         ("for how many days can I keep a book", 3), ("what time does class begin in the morning", 0),
         ("what colour dress do students wear", 2)]


def words(p):
    return [w.strip(".,;?").lower() for w in p.split() if w.strip(".,;?")]


def simple(q):                              # count of shared words
    s = set(words(q))
    return sorted(range(len(docs)), key=lambda i: -len(s & set(words(docs[i]))))


def bm25(q, k1=1.5, b=0.75):
    D = [words(d) for d in docs]
    avg = sum(map(len, D)) / len(D)
    df = Counter(w for d in D for w in set(d))
    def score(d):
        tf = Counter(d)
        return sum(math.log(1 + (len(D) - df[w] + 0.5) / (df[w] + 0.5)) * tf[w] * (k1 + 1)
                   / (tf[w] + k1 * (1 - b + b * len(d) / avg)) for w in words(q) if w in tf)
    s = [score(d) for d in D]
    return sorted(range(len(docs)), key=lambda i: -s[i])


for name, search in [("shared words", simple), ("BM25", bm25)]:
    correct = sum(search(q)[0] == ans for q, ans in tests)
    print(f"{name}: hit rate @1 = {correct}/{len(tests)}")
    for q, ans in tests:
        if search(q)[0] != ans:
            print("   missed:", q)

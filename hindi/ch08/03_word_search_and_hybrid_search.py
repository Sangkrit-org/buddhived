# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 8, 8.4 शब्द-खोज और मिश्रित खोज (hybrid)
# https://github.com/Sangkrit-org/buddhived

import math
from collections import Counter


def shabd(p: str) -> list[str]:
    return [w.strip("।,.?!:;\"'()") for w in p.split() if w.strip("।,.?!:;\"'()")]


def bm25(prashn: str, docs: list[str], k1: float = 1.5, b: float = 0.75) -> list[float]:
    """प्रसिद्ध BM25 शब्द-खोज: दुर्लभ शब्दों का मेल अधिक मूल्यवान।"""
    D = [shabd(d) for d in docs]
    avg = sum(map(len, D)) / len(D)
    df = Counter(w for d in D for w in set(d))
    ank = []
    for d in D:
        tf = Counter(d)
        s = 0.0
        for w in shabd(prashn):
            if w in tf:
                idf = math.log(1 + (len(D) - df[w] + 0.5) / (df[w] + 0.5))
                s += idf * tf[w] * (k1 + 1) / (tf[w] + k1 * (1 - b + b * len(d) / avg))
        ank.append(s)
    return ank


def rrf(kram_suchiyan: list[list[int]], k: int = 60) -> list[int]:
    """Reciprocal Rank Fusion: कई खोजों के क्रम मिलाकर एक क्रम बनाता है।"""
    ank = Counter()
    for kram in kram_suchiyan:
        for sthan, i in enumerate(kram):
            ank[i] += 1 / (k + sthan + 1)
    return [i for i, _ in ank.most_common()]


docs = ["बिजली का बिल हर महीने की 20 तारीख तक भरना है। उपभोक्ता सङ्ख्या 12345 है।",
        "दूध वाला सुबह 6 बजे आता है और महीने के अन्त में हिसाब होता है।",
        "गेहूँ की बुवाई नवम्बर में होती है, पहली सिञ्चाई 21 दिन बाद।"]
s = bm25("उपभोक्ता सङ्ख्या क्या है", docs)
shabd_kram = sorted(range(len(docs)), key=lambda i: -s[i])
arth_kram = [1, 0, 2]                       # मान लो अर्थ-खोज ने यह क्रम दिया
print("शब्द-खोज:", shabd_kram, "मिश्रित:", rrf([shabd_kram, arth_kram]))

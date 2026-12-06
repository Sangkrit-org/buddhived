# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 8, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

import math
from collections import Counter

docs = ["विद्यालय सुबह 8 बजे खुलता है और दोपहर 2 बजे बन्द होता है।",
        "शुल्क हर तिमाही की 10 तारीख तक जमा करना है। देर होने पर 50 रुपये विलम्ब शुल्क।",
        "कक्षा 9 की यूनिफ़ॉर्म नीली कमीज़ और ग्रे पैण्ट है।",
        "पुस्तकालय पुस्तक 14 दिन के लिए देता है; खोने पर पुस्तक का मूल्य देना होगा।",
        "अभिभावक-शिक्षक बैठक हर महीने के दूसरे शनिवार को होती है।"]
pariksha = [("शुल्क कब तक जमा करें", 1), ("विलम्ब शुल्क कितना है", 1), ("बैठक कब होती है", 4),
            ("पुस्तक कितने दिन रख सकते हैं", 3), ("स्कूल सुबह कब लगता", 0), ("पोशाक का रङ्ग क्या", 2)]


def shabd(p):
    return [w.strip("।,;?") for w in p.split() if w.strip("।,;?")]


def saral(prashn):                          # साझा शब्दों की गिनती
    q = set(shabd(prashn))
    return sorted(range(len(docs)), key=lambda i: -len(q & set(shabd(docs[i]))))


def bm25(prashn, k1=1.5, b=0.75):
    D = [shabd(d) for d in docs]
    avg = sum(map(len, D)) / len(D)
    df = Counter(w for d in D for w in set(d))
    def ank(d):
        tf = Counter(d)
        return sum(math.log(1 + (len(D) - df[w] + 0.5) / (df[w] + 0.5)) * tf[w] * (k1 + 1)
                   / (tf[w] + k1 * (1 - b + b * len(d) / avg)) for w in shabd(prashn) if w in tf)
    s = [ank(d) for d in D]
    return sorted(range(len(docs)), key=lambda i: -s[i])


for naam, khoj in [("साझा शब्द", saral), ("BM25", bm25)]:
    sahi = sum(khoj(p)[0] == ans for p, ans in pariksha)
    print(f"{naam}: hit rate @1 = {sahi}/{len(pariksha)}")
    for p, ans in pariksha:
        if khoj(p)[0] != ans:
            print("   चूका:", p)

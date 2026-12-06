# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 8, 8.6 RAG को परखना
# https://github.com/Sangkrit-org/buddhived

def hit_rate(pariksha: list[dict], khoj, k: int = 3) -> float:
    """कितने प्रश्नों में सही अंश पहले k परिणामों में आया।"""
    sahi = sum(1 for p in pariksha if p["sahi_ansh"] in khoj(p["prashn"])[:k])
    return sahi / len(pariksha)


pariksha = [{"prashn": "उपभोक्ता सङ्ख्या क्या है", "sahi_ansh": 0},
            {"prashn": "दूध वाला कब आता है", "sahi_ansh": 1},
            {"prashn": "पहली सिञ्चाई कब करें", "sahi_ansh": 2}]
docs = ["बिजली का बिल हर महीने की 20 तारीख तक भरना है। उपभोक्ता सङ्ख्या 12345 है।",
        "दूध वाला सुबह 6 बजे आता है और महीने के अन्त में हिसाब होता है।",
        "गेहूँ की बुवाई नवम्बर में होती है, पहली सिञ्चाई 21 दिन बाद।"]


def saral_khoj(prashn):              # अभ्यास के लिए: साझा शब्दों की गिनती
    q = set(prashn.split())
    return sorted(range(len(docs)), key=lambda i: -len(q & set(docs[i].split())))


print("hit rate @1:", round(hit_rate(pariksha, saral_khoj, k=1), 2))

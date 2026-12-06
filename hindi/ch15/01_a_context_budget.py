# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 15, 15.3 सन्दर्भ का बजट
# https://github.com/Sangkrit-org/buddhived

import ollama

MODEL = "qwen3:8b"
SEEMA = 6000                       # इतिहास के लिए टोकन-बजट


def anumaan_token(paath: str) -> int:
    return len(paath) // 3 + 1      # मोटा अनुमान; सही गिनती के लिए tokenizer (6.2)


def itihas_sanbhalo(baaten: list[dict]) -> list[dict]:
    """पुरानी बातों का सार बनाओ, अन्तिम छह बातें ज्यों की त्यों रखो।"""
    kul = sum(anumaan_token(b["content"]) for b in baaten)
    if kul <= SEEMA or len(baaten) <= 7:
        return baaten
    system, purani, nayi = baaten[0], baaten[1:-6], baaten[-6:]
    paath = "\n".join(f"{b['role']}: {b['content']}" for b in purani)
    r = ollama.chat(model=MODEL, think=False, messages=[{"role": "user", "content":
        "इस बातचीत का 10 पङ्क्तियों में सार लिखो। हर निर्णय, सङ्ख्या, नाम और "
        "अधूरा काम अवश्य रखो:\n\n" + paath}])
    saar = {"role": "user", "content": "[पिछली बातचीत का सार]\n" + r.message.content}
    return [system, saar] + nayi

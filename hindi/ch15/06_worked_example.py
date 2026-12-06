# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 15, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

def sandarbh_banao(prashn: str, bachcha: str, baaten: list[dict],
                   ansh: list[dict], tathya: dict) -> list[dict]:
    niyam = ("तुम विद्यालय के अभिभावक-सहायक हो। केवल दिए गए सन्दर्भ से उत्तर दो; "
             "फ़ीस-माफ़ी या प्रवेश के निर्णय कार्यालय के हैं, उन्हें manushya_ko_saunpo से भेजो।")
    bachche_ke = "\n".join(f"- {k}: {v}" for k, v in tathya.get(bachcha, {}).items())
    mile = arth_khoj(prashn, ansh, k=3)                       # 8.3
    ansh_paath = "\n\n".join(f"[{i + 1}] ({a['srot']}) {a['paath']}" for i, (_, a) in enumerate(mile))
    system = {"role": "system", "content":
              f"{niyam}\n\nइस बच्चे के तथ्य:\n{bachche_ke}\n\nप्रासङ्गिक अंश:\n{ansh_paath}"}
    itihas = itihas_sanbhalo([system] + baaten[-20:])          # 15.3
    return itihas + [{"role": "user", "content": prashn}]

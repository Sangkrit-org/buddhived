# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 8, 8.7 एजेण्टिक RAG और ग्राफ़-RAG
# https://github.com/Sangkrit-org/buddhived

import json


def agentic_uttar(prashn: str, ansh: list[dict], model="qwen3:8b", max_khoj: int = 3) -> str:
    """मॉडल स्वयं तय करे कि क्या खोजना है, और कब रुकना है।"""
    mile = {}
    khoj_shabd = prashn
    for _ in range(max_khoj):                              # खोजों की सीमा
        for _, a in arth_khoj(khoj_shabd, ansh, k=3):       # 8.3 वाली अर्थ-खोज
            mile[a["paath"]] = a
        sandarbh = "\n".join(f"- ({a['srot']}) {p}" for p, a in mile.items())
        r = ollama.chat(model=model, think=False, format="json", messages=[{
            "role": "user",
            "content": f"प्रश्न: {prashn}\nअब तक मिला:\n{sandarbh}\n\n"
                       'जानकारी पूरी है तो {"poora": true} लौटाओ, '
                       'नहीं तो {"poora": false, "agli_khoj": "..."} लौटाओ।'}])
        nirnay = json.loads(r.message.content)
        if nirnay.get("poora"):
            break
        khoj_shabd = nirnay.get("agli_khoj", prashn)
    return uttar(prashn, list(mile.values()))               # 8.5: स्रोत सहित उत्तर

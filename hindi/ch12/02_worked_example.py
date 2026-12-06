# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 12, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

import hashlib
import time

CACHE: dict[str, tuple[float, str]] = {}
JEEVAN = 24 * 3600                      # उत्तर 24 घण्टे तक मान्य


def kunji(prashn: str) -> str:
    saaf = " ".join(prashn.lower().split())          # खाली जगह और बड़े-छोटे अक्षर का अन्तर मिटाओ
    return hashlib.sha256(saaf.encode("utf-8")).hexdigest()


def uttar(prashn: str, model_fn) -> tuple[str, bool]:
    k = kunji(prashn)
    if k in CACHE and time.time() - CACHE[k][0] < JEEVAN:
        return CACHE[k][1], True                      # cache से, मुफ़्त और तुरन्त
    u = model_fn(prashn)
    CACHE[k] = (time.time(), u)
    return u, False


def dheema_model(p):                                  # असली में LLM; यहाँ नक़ल
    time.sleep(0.3)
    return f"उत्तर: {p[:20]}"


for p in ["दुकान कितने बजे खुलती है?", "दुकान  कितने बजे खुलती है?", "छुट्टी कब है?", "दुकान कितने बजे खुलती है?"]:
    shuru = time.perf_counter()
    u, cache_se = uttar(p, dheema_model)
    print(f"{'cache' if cache_se else 'मॉडल'}: {(time.perf_counter() - shuru) * 1000:.0f} ms")

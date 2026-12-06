# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 15, 15.4 उपकरण-परिणाम और उपकरणों का सन्दर्भ
# https://github.com/Sangkrit-org/buddhived

def chhota_karo(parinaam: str, seema: int = 1500) -> str:
    """उपकरण का बड़ा परिणाम सन्दर्भ में डालने से पहले छोटा करो।"""
    if len(parinaam) <= seema:
        return parinaam
    baaki = len(parinaam) - seema
    return (parinaam[:seema] + f"\n… ({baaki} अक्षर और हैं; आगे का भाग चाहिए तो "
            "वही उपकरण shuru=" + str(seema) + " के साथ फिर बुलाओ)")

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 1, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

# हर दिन का दूध (लीटर); None = उस दिन दूध नहीं आया
doodh = [2, 2, 1.5, None, 2, 2, 2.5, 2, None, 2, 1.5, 2, 2, 2, 2]
DAR = 64                        # रुपये प्रति लीटर


def hisaab(din_ka_doodh: list, dar: float) -> dict:
    """महीने का दूध, छुट्टी के दिन और बिल लौटाता है।"""
    aaya = [l for l in din_ka_doodh if l is not None]
    chhutti = [i + 1 for i, l in enumerate(din_ka_doodh) if l is None]
    kul = sum(aaya)
    return {"कुल_लीटर": kul, "छुट्टी_के_दिन": chhutti, "बिल": round(kul * dar)}


h = hisaab(doodh, DAR)
print(h)
assert h["कुल_लीटर"] == 25.5 and h["बिल"] == 1632
print(f"दूधवाले को {h['बिल']} रुपये दो; {len(h['छुट्टी_के_दिन'])} दिन दूध नहीं आया।")

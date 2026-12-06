# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 14, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

# ये पङ्क्तियाँ sahayak.py में जोड़ें।

BIKRI_FILE = GHAR / "bikri.csv"

def bikri_jodo(vastu: str, matra: float, dar: float) -> str:
    """आज की एक बिक्री दर्ज करता है।

    Args:
      vastu: बिकी वस्तु का नाम
      matra: कितनी मात्रा बिकी
      dar: एक इकाई की दर, रुपये में
    """
    matra, dar = float(matra), float(dar)
    if matra <= 0 or dar <= 0:
        return "मात्रा और दर शून्य से अधिक हों।"
    _jodo(BIKRI_FILE, ["तिथि", "वस्तु", "मात्रा", "दर", "रकम"],
          [date.today().isoformat(), vastu, matra, dar, matra * dar])
    return f"दर्ज किया: {vastu} {matra:g} × {dar:g} = {matra * dar:.0f} रुपये"


def bikri_saransh(tithi: str) -> str:
    """किसी दिन या महीने की वस्तुवार और कुल बिक्री बताता है।

    Args:
      tithi: दिन YYYY-MM-DD या महीना YYYY-MM
    """
    jod = {}
    for k in _padho(BIKRI_FILE):
        if k["तिथि"].startswith(tithi):
            jod[k["वस्तु"]] = jod.get(k["वस्तु"], 0) + float(k["रकम"])
    if not jod:
        return f"{tithi} में कोई बिक्री दर्ज नहीं है।"
    pankti = [f"{v}: {r:.0f}" for v, r in sorted(jod.items(), key=lambda x: -x[1])]
    return "\n".join(pankti) + f"\nकुल बिक्री: {sum(jod.values()):.0f} रुपये"


UPKARAN["bikri_jodo"] = bikri_jodo
UPKARAN["bikri_saransh"] = bikri_saransh
BINA_PUCHHE.add("bikri_saransh")

SWAROOP["dukan"] = {
    "naam": "दुकान-सहायक",
    "kaam": "तुम इस दुकान के सहायक हो। बिक्री दर्ज करो, दिन और महीने का हिसाब बताओ, और ग्राहकों के लिए सूचना या ऑफ़र के मसौदे फ़ाइल में लिखो।",
    "upkaran": ["aaj_ki_tithi", "bikri_jodo", "bikri_saransh", "kharch_jodo", "kharch_saransh", "file_likho"],
}

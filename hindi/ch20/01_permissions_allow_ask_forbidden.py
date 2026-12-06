# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 20, 20.4 अनुमतियाँ: अनुमति, पूछो, वर्जित
# https://github.com/Sangkrit-org/buddhived

NITI = {
    "gyan_khojo": "anumati",       # ज्ञान-आधार में खोज
    "abhyas_banao": "anumati",
    "file_likho": "poochho",       # केवल कार्य-फ़ोल्डर में
    "sandesh_bhejo": "varjit",
}


def chalao(upkaran: str, karya, **tarka):
    star = NITI.get(upkaran, "varjit")
    if star == "varjit":
        return f"'{upkaran}' की अनुमति नहीं है।"
    if star == "poochho":
        print(f"एजेण्ट '{upkaran}' चलाना चाहता है:")
        for k, v in tarka.items():
            print(f"   {k} = {str(v)[:300]}")
        if input("अनुमति दें? (हाँ/नहीं) ").strip() != "हाँ":
            return "मनुष्य ने मना किया।"
    return karya(**tarka)

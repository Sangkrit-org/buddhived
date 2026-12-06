# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 8, 8.2 पाठ निकालना और बाँटना
# https://github.com/Sangkrit-org/buddhived

def anuchhed_tukde(paath: str, adhiktam: int = 600) -> list[str]:
    """अनुच्छेदों को जोड़ते हुए लगभग `adhiktam` अक्षरों के अंश बनाता है।"""
    ansh, chalu = [], ""
    for anu in [a.strip() for a in paath.split("\n\n") if a.strip()]:
        if chalu and len(chalu) + len(anu) > adhiktam:
            ansh.append(chalu)
            chalu = chalu[-100:]            # पिछले अंश की अन्तिम पङ्क्ति साथ ले चलो
        chalu = (chalu + "\n\n" + anu).strip()
    if chalu:
        ansh.append(chalu)
    return ansh


paath = "बिजली का बिल हर महीने की 20 तारीख तक भरना है।\n\nदूध वाला सुबह 6 बजे आता है।\n\n" * 20
tukde = anuchhed_tukde(paath)
print(len(tukde), "अंश; पहला:", len(tukde[0]), "अक्षर")

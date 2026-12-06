# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 3, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

import pandas as pd

jama = pd.DataFrame({
    "सदस्य": ["सीता", "गीता", "राधा", "सीता", "गीता", "सीता", "गीता", "राधा"],
    "महीना": ["सितम्बर", "सितम्बर", "सितम्बर", "अक्टूबर", "अक्टूबर", "नवम्बर", "नवम्बर", "नवम्बर"],
    "रकम": [200, 200, 200, 200, 150, 200, 200, 200],
})
talika = jama.pivot_table(index="सदस्य", columns="महीना", values="रकम", aggfunc="sum")
talika = talika[["सितम्बर", "अक्टूबर", "नवम्बर"]]
print(talika)

baaki = talika.isna() | (talika < 200)
for sadasya, mahina in zip(*baaki.to_numpy().nonzero()):
    print(f"ध्यान दो: {talika.index[sadasya]}, {talika.columns[mahina]}")
print("कुल बचत:", int(jama["रकम"].sum()), "रुपये")

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 14, 14.6 काम सौंपो: हर सुबह अपने-आप दैनिक सार
# https://github.com/Sangkrit-org/buddhived

"""हर सुबह अपने-आप चलने वाला काम (अध्याय 14)

यह बिना तुमसे पूछे चलता है, इसलिए इसमें केवल पढ़ने वाले उपकरण हैं।
परिणाम: sahayak_data/karya/dainik_YYYY-MM-DD.md
"""
from datetime import date

import ollama

from sahayak import KARYA, MODEL, kaam_suchi, kharch_saransh

aaj = date.today()
kaam = kaam_suchi()
kharch = kharch_saransh(aaj.strftime("%Y-%m"))

prashn = f"""आज {aaj.isoformat()} है। नीचे मेरी बाकी काम-सूची और इस महीने का खर्च है।
तीन हिस्सों में छोटा दैनिक सार लिखो:
1. आज और कल के ज़रूरी काम (तिथि बीत गई हो तो सबसे ऊपर, "देर" लिखकर)
2. इस महीने का खर्च एक पङ्क्ति में
3. आज के लिए एक छोटा सुझाव
केवल नीचे दी गई जानकारी का प्रयोग करो।

काम-सूची:
{kaam}

खर्च:
{kharch}"""

r = ollama.chat(model=MODEL, messages=[{"role": "user", "content": prashn}], think=False)
file = KARYA / f"dainik_{aaj.isoformat()}.md"
file.write_text(f"# दैनिक सार, {aaj.isoformat()}\n\n{r.message.content}\n", encoding="utf-8")
print("सार बना:", file)

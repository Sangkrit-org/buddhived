# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 19, 19.7 अर्पण: क्या दें, क्या कभी न दें
# https://github.com/Sangkrit-org/buddhived

"""arpan.py — ॐ के लिए अर्पण-पुलिन्दा बनाना"""
import hashlib
import json
import sys
import zipfile
from datetime import date

from om_ke_liye import jaancho

naam, aadhaar_sanskaran, data_file, parinam_file = sys.argv[1:5]

dosh = jaancho(data_file)
if dosh:
    sys.exit("पहले ये दोष ठीक करो:\n" + "\n".join(dosh))
parinam = json.load(open(parinam_file, encoding="utf-8"))
if not parinam["uttirn"]:
    sys.exit("परख में उत्तीर्ण होने के बाद ही अर्पण करो।")

data = open(data_file, "rb").read()
ghoshna = f"""# अर्पण-घोषणा
एआई शिक्षक: {naam}
आधार: ॐ {aadhaar_sanskaran}
दिनाङ्क: {date.today()}
इकाइयाँ: {data.decode("utf-8").count(chr(10))}
परख-अङ्क: {parinam["kul"]}
डेटा का SHA-256: {hashlib.sha256(data).hexdigest()}
लाइसेंस: डेटा CC BY-SA 4.0
घोषणा: इसमें किसी की निजी जानकारी नहीं है; माता-पिता ने इसे पढ़ कर स्वीकृत किया है।
माता-पिता के हस्ताक्षर: ____________
"""
with zipfile.ZipFile(f"arpan_{naam}_{date.today()}.zip", "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("data.jsonl", data)
    z.writestr("pariksha_parinam.json", json.dumps(parinam, ensure_ascii=False, indent=1))
    z.writestr("ghoshna.md", ghoshna)
print("अर्पण-पुलिन्दा तैयार है।")

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 10, हल किया हुआ उदाहरण
# https://github.com/Sangkrit-org/buddhived

import csv
import io
import json
import random

kaccha_csv = """lekh,saar
"नगर निगम ने सोमवार से नई कचरा-गाड़ी सेवा शुरू की, जो हर वार्ड में सुबह आएगी।","नगर निगम की नई कचरा-गाड़ी सेवा सोमवार से हर वार्ड में सुबह आएगी।"
"किसान मेले में इस बार 40 स्टॉल लगे और जैविक खाद पर प्रशिक्षण भी हुआ।","किसान मेले में 40 स्टॉल लगे; जैविक खाद का प्रशिक्षण भी हुआ।"
"विद्यालय में विज्ञान प्रदर्शनी हुई, जिसमें 120 विद्यार्थियों ने भाग लिया।","विज्ञान प्रदर्शनी में 120 विद्यार्थियों ने भाग लिया।"
"बारिश के कारण मण्डी में सब्ज़ियों की आवक घटी और भाव बढ़े।","बारिश से मण्डी में सब्ज़ियों की आवक घटी, भाव बढ़े।"
"""
SYSTEM = "तुम समाचार का एक-दो पङ्क्ति का सरल हिन्दी सार लिखते हो।"

pankti = list(csv.DictReader(io.StringIO(kaccha_csv)))
random.seed(0)
random.shuffle(pankti)
n_test = max(1, len(pankti) // 10)
for naam, bhaag in [("test.jsonl", pankti[:n_test]), ("train.jsonl", pankti[n_test:])]:
    with open(naam, "w", encoding="utf-8") as f:
        for p in bhaag:
            udaharan = {"messages": [{"role": "system", "content": SYSTEM},
                                     {"role": "user", "content": p["lekh"].strip()},
                                     {"role": "assistant", "content": p["saar"].strip()}]}
            f.write(json.dumps(udaharan, ensure_ascii=False) + "\n")
    print(naam, len(bhaag), "उदाहरण")

pehla = json.loads(open("train.jsonl", encoding="utf-8").readline())
assert [m["role"] for m in pehla["messages"]] == ["system", "user", "assistant"]
print("ढाँचा ठीक है")

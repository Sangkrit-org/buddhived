# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 3, 3.5 JSON और API से डेटा
# https://github.com/Sangkrit-org/buddhived

import json

uttar = '{"shahar": "लखनऊ", "taapmaan": [21, 23, 25, 24]}'
d = json.loads(uttar)
print(d["shahar"], sum(d["taapmaan"]) / len(d["taapmaan"]))
print(json.dumps(d, ensure_ascii=False, indent=2))

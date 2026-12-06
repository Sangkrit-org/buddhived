# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 19, 19.6 ढालना: जब ज्ञान-आधार पर्याप्त न रहे
# https://github.com/Sangkrit-org/buddhived

import json


def prashikshan_data(files: list[str], out="prashikshan.jsonl"):
    with open(out, "w", encoding="utf-8") as o:
        for f in files:
            for pankti in open(f, encoding="utf-8"):
                if not pankti.strip():
                    continue
                x = json.loads(pankti)
                if x["prakar"] == "samvad":
                    baat = [{"role": "user", "content": x["shishya"]},
                            {"role": "assistant", "content": x["shikshak"]}]
                elif x["prakar"] == "prashnottar" and x.get("sanket"):
                    baat = [{"role": "user", "content": x["prashn"]},
                            {"role": "assistant", "content": "पहले यह सोचो: " + x["sanket"][0]}]
                else:
                    continue
                o.write(json.dumps({"messages": baat}, ensure_ascii=False) + "\n")

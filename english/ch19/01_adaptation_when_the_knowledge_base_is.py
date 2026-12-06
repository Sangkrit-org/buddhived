# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Rajendra Kumar Pandey
# Buddhived (बुद्धिवेद): AI Programming: Chapter 19, 19.6 Adaptation: when the knowledge base is no longer enough
# https://github.com/Sangkrit-org/buddhived

import json


def training_data(files: list[str], out="training.jsonl"):
    with open(out, "w", encoding="utf-8") as o:
        for f in files:
            for line in open(f, encoding="utf-8"):
                if not line.strip():
                    continue
                x = json.loads(line)
                if x["type"] == "dialogue":
                    talk = [{"role": "user", "content": x["student"]},
                            {"role": "assistant", "content": x["teacher"]}]
                elif x["type"] == "qa" and x.get("hints"):
                    talk = [{"role": "user", "content": x["question"]},
                            {"role": "assistant", "content": "First think about this: " + x["hints"][0]}]
                else:
                    continue
                o.write(json.dumps({"messages": talk}, ensure_ascii=False) + "\n")
